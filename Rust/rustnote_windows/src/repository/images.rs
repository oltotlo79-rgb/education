//! ノートに付ける画像の保存・読み出し・削除。
//!
//! 画像は note_images 表の BYTEA の列にしまう（別のファイル置き場は使わない）。
//! 持ち主の確かめ方: 画像の表には持ち主の列が無いので、notes と JOIN して
//! `notes.user_id = 持ち主` を WHERE に入れる。他人の画像は「見つからない」扱いになる。

use async_trait::async_trait;
use tokio_postgres::Row;

use super::{invalid_data, jst};
use crate::db::Db;
use crate::domain::{
    ImageBytes, ImageId, MAX_IMAGES_PER_NOTE, NewImage, NoteId, NoteImage, UserId,
};
use crate::error::RepoError;
use crate::images::CONTENT_TYPE;

/// 画像の保存先に求める約束
#[async_trait]
pub trait ImageRepository {
    /// 自分のノートに画像を足す。
    /// ノートが無ければ RepoError::NotFound、上限の数に達していれば RepoError::TooMany
    async fn insert(&self, owner: UserId, note: NoteId, image: &NewImage)
    -> Result<NoteImage, RepoError>;

    /// 自分のノートの画像の一覧（中身は含めない。古い順）
    async fn list(&self, owner: UserId, note: NoteId) -> Result<Vec<NoteImage>, RepoError>;

    /// 画像の中身を読む。thumb が true ならサムネイル（他人の画像・無い画像は None）
    async fn bytes(
        &self,
        owner: UserId,
        note: NoteId,
        id: ImageId,
        thumb: bool,
    ) -> Result<Option<ImageBytes>, RepoError>;

    /// 画像を消す（無ければ RepoError::NotFound）
    async fn delete(&self, owner: UserId, note: NoteId, id: ImageId) -> Result<(), RepoError>;
}

/// 一覧で読む列（row_to_image の順番と合わせる）。中身（data・thumb）は読まない
fn image_columns() -> String {
    format!(
        "i.id, i.note_id, i.file_name, i.width, i.height, i.original_bytes, octet_length(i.data)::BIGINT, {}",
        jst("i.created_at")
    )
}

/// PostgreSQL に保存する実装
pub struct PgImageRepository {
    db: Db,
}

impl PgImageRepository {
    pub fn new(db: Db) -> Self {
        Self { db }
    }
}

#[async_trait]
impl ImageRepository for PgImageRepository {
    async fn insert(
        &self,
        owner: UserId,
        note: NoteId,
        image: &NewImage,
    ) -> Result<NoteImage, RepoError> {
        let mut client = self.db.client().await?;
        // 「数を数えてから足す」を 1 つのトランザクションにまとめる
        let tx = client.transaction().await?;
        // ノートの行に鍵をかける（FOR UPDATE）。同じノートに同時に 2 枚送られても、
        // 数えるのと足すのが順番に行われ、上限を超えない
        let found = tx
            .query_opt(
                "SELECT id FROM notes WHERE id = $1 AND user_id = $2 FOR UPDATE",
                &[&note.get(), &owner.get()],
            )
            .await?;
        if found.is_none() {
            return Err(RepoError::NotFound);
        }
        let count: i64 = tx
            .query_one("SELECT COUNT(*) FROM note_images WHERE note_id = $1", &[&note.get()])
            .await?
            .try_get(0)?;
        if count >= MAX_IMAGES_PER_NOTE {
            return Err(RepoError::TooMany(MAX_IMAGES_PER_NOTE));
        }
        let width = i32::try_from(image.compressed.width).map_err(|e| invalid_data("width", e))?;
        let height =
            i32::try_from(image.compressed.height).map_err(|e| invalid_data("height", e))?;
        let original = i32::try_from(image.original_bytes).map_err(|e| invalid_data("size", e))?;
        let sql = format!(
            "WITH i AS (
                INSERT INTO note_images
                    (note_id, file_name, content_type, width, height, original_bytes, data, thumb)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
                RETURNING *
             )
             SELECT {} FROM i",
            image_columns()
        );
        // Vec<u8> は、そのまま BYTEA として渡せる
        let row = tx
            .query_one(
                &sql,
                &[
                    &note.get(),
                    &image.file_name,
                    &CONTENT_TYPE,
                    &width,
                    &height,
                    &original,
                    &image.compressed.data,
                    &image.compressed.thumb,
                ],
            )
            .await?;
        let saved = row_to_image(&row)?;
        // ノートの更新日時も新しくする（一覧で上に来る）。中身が変わったので version も上げる
        tx.execute(
            "UPDATE notes SET updated_at = now(), version = version + 1 WHERE id = $1",
            &[&note.get()],
        )
        .await?;
        tx.commit().await?;
        Ok(saved)
    }

    async fn list(&self, owner: UserId, note: NoteId) -> Result<Vec<NoteImage>, RepoError> {
        let client = self.db.client().await?;
        let sql = format!(
            "SELECT {} FROM note_images i JOIN notes n ON n.id = i.note_id
              WHERE i.note_id = $1 AND n.user_id = $2
              ORDER BY i.id",
            image_columns()
        );
        let rows = client.query(&sql, &[&note.get(), &owner.get()]).await?;
        rows.iter().map(row_to_image).collect()
    }

    async fn bytes(
        &self,
        owner: UserId,
        note: NoteId,
        id: ImageId,
        thumb: bool,
    ) -> Result<Option<ImageBytes>, RepoError> {
        let client = self.db.client().await?;
        // 列の名前は SQL の値（$1 など）にできないので、2 つの決まった文から選ぶ
        // （利用者の入力を SQL の文に混ぜないため）
        let sql = if thumb {
            "SELECT i.content_type, i.thumb FROM note_images i JOIN notes n ON n.id = i.note_id
              WHERE i.id = $1 AND i.note_id = $2 AND n.user_id = $3"
        } else {
            "SELECT i.content_type, i.data FROM note_images i JOIN notes n ON n.id = i.note_id
              WHERE i.id = $1 AND i.note_id = $2 AND n.user_id = $3"
        };
        let row = client
            .query_opt(sql, &[&id.get(), &note.get(), &owner.get()])
            .await?;
        match row {
            Some(row) => Ok(Some(ImageBytes {
                content_type: row.try_get(0)?,
                bytes: row.try_get(1)?,
            })),
            None => Ok(None),
        }
    }

    async fn delete(&self, owner: UserId, note: NoteId, id: ImageId) -> Result<(), RepoError> {
        let client = self.db.client().await?;
        // USING で notes を結び付け、自分のノートの画像だけを消す
        let deleted = client
            .execute(
                "DELETE FROM note_images i USING notes n
                  WHERE n.id = i.note_id AND i.id = $1 AND i.note_id = $2 AND n.user_id = $3",
                &[&id.get(), &note.get(), &owner.get()],
            )
            .await?;
        if deleted == 0 {
            return Err(RepoError::NotFound);
        }
        Ok(())
    }
}

/// 行を NoteImage に変える（列の順番は image_columns と同じ）
fn row_to_image(row: &Row) -> Result<NoteImage, RepoError> {
    let id = ImageId::new(row.try_get::<_, i64>(0)?).map_err(|e| invalid_data("note_images.id", e))?;
    let note_id =
        NoteId::new(row.try_get::<_, i64>(1)?).map_err(|e| invalid_data("note_images.note_id", e))?;
    Ok(NoteImage {
        id,
        note_id,
        file_name: row.try_get(2)?,
        width: row.try_get(3)?,
        height: row.try_get(4)?,
        original_bytes: row.try_get(5)?,
        stored_bytes: row.try_get(6)?,
        created_at: row.try_get(7)?,
    })
}
