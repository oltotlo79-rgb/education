//! リポジトリの結合テスト: 本物の PostgreSQL（テストごとのスキーマ）に対して読み書きする。
//! 実行: cargo test --test repository

mod common;

use std::time::{Duration, SystemTime};

use rustnote::{
    db::{self, MIGRATIONS},
    domain::{
        MAX_IMAGES_PER_NOTE, NewImage, NewNote, NoteQuery, PER_PAGE, User, WindowsAccount,
    },
    error::RepoError,
    images::Compressed,
    repository::{
        ImageRepository, NoteRepository, PgImageRepository, PgNoteRepository,
        PgSessionRepository, PgUserRepository, SessionRepository, UserRepository,
    },
};
use topcoat::session::TokenHash;

/// テスト用のユーザーを作る（例: "TEST\\alice"）
async fn create_user(users: &PgUserRepository, account: &str) -> User {
    let account = WindowsAccount::parse(account).unwrap();
    users.upsert_by_account(&account).await.unwrap()
}

fn new_note(title: &str, body: &str) -> NewNote {
    NewNote::parse(title, body).unwrap()
}

/// 中身はでたらめでよい、保存の試し用の画像
fn new_image(name: &str) -> NewImage {
    NewImage {
        file_name: name.to_string(),
        original_bytes: 5000,
        compressed: Compressed {
            data: vec![1; 300],
            thumb: vec![2; 30],
            width: 40,
            height: 30,
        },
    }
}

#[tokio::test]
async fn migrations_are_applied_only_once() {
    let test = common::test_db().await;
    // test_db() で1回適用済みなので、2回目は何も適用されない
    let applied = db::migrate(&test.db).await.unwrap();
    assert!(applied.is_empty());

    let client = test.db.client().await.unwrap();
    let count: i64 = client
        .query_one("SELECT COUNT(*) FROM schema_migrations", &[])
        .await
        .unwrap()
        .get(0);
    assert_eq!(count, MIGRATIONS.len() as i64);
}

#[tokio::test]
async fn same_account_in_different_case_is_one_user() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let first = create_user(&users, "TEST\\Alice").await;
    // 大文字と小文字が違っても、同じ人（同じ行）になる。表示用の名前は新しいほうに変わる
    let second = create_user(&users, "test\\alice").await;
    assert_eq!(first.id, second.id);
    assert_eq!(second.account.as_str(), "test\\alice");

    let found = users
        .find_by_account(&WindowsAccount::parse("TEST\\ALICE").unwrap())
        .await
        .unwrap()
        .unwrap();
    assert_eq!(found.id, first.id);
    let nobody = WindowsAccount::parse("TEST\\nobody").unwrap();
    assert!(users.find_by_account(&nobody).await.unwrap().is_none());
}

#[tokio::test]
async fn notes_are_isolated_per_owner() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let bob = create_user(&users, "TEST\\bob").await;

    let note = notes
        .insert(alice.id, &new_note("買い物", "牛乳"))
        .await
        .unwrap();
    assert_eq!(note.title, "買い物");
    assert_eq!(note.version, 1);
    assert!(!note.done);

    // 持ち主なら見つかる。他人からは見えない
    assert!(notes.find(alice.id, note.id).await.unwrap().is_some());
    assert!(notes.find(bob.id, note.id).await.unwrap().is_none());

    // 他人は更新・切り替え・削除もできない（NotFound）
    let changed = new_note("乗っ取り", "");
    assert!(matches!(
        notes.update(bob.id, note.id, &changed, 1).await,
        Err(RepoError::NotFound)
    ));
    assert!(matches!(
        notes.toggle_done(bob.id, note.id).await,
        Err(RepoError::NotFound)
    ));
    assert!(matches!(
        notes.delete(bob.id, note.id).await,
        Err(RepoError::NotFound)
    ));
}

#[tokio::test]
async fn update_uses_optimistic_locking() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("初版", "")).await.unwrap();

    // version 1 で更新 → 成功して version 2 になる
    let updated = notes
        .update(alice.id, note.id, &new_note("第2版", "本文"), 1)
        .await
        .unwrap();
    assert_eq!(updated.title, "第2版");
    assert_eq!(updated.version, 2);

    // 古い version 1 のまま更新しようとすると VersionMismatch
    let stale = notes
        .update(alice.id, note.id, &new_note("古い画面から", ""), 1)
        .await;
    assert!(matches!(stale, Err(RepoError::VersionMismatch)));

    // 中身は第2版のまま
    let current = notes.find(alice.id, note.id).await.unwrap().unwrap();
    assert_eq!(current.title, "第2版");
}

#[tokio::test]
async fn toggle_and_delete() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("宿題", "")).await.unwrap();

    let toggled = notes.toggle_done(alice.id, note.id).await.unwrap();
    assert!(toggled.done);
    assert_eq!(toggled.version, 2);
    let toggled = notes.toggle_done(alice.id, note.id).await.unwrap();
    assert!(!toggled.done);

    notes.delete(alice.id, note.id).await.unwrap();
    assert!(notes.find(alice.id, note.id).await.unwrap().is_none());
    assert!(matches!(
        notes.delete(alice.id, note.id).await,
        Err(RepoError::NotFound)
    ));
}

#[tokio::test]
async fn search_filters_by_keyword_and_paginates() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let bob = create_user(&users, "TEST\\bob").await;

    // alice のノートを PER_PAGE + 1 件（21件）、bob のノートを1件
    for i in 1..=(PER_PAGE + 1) {
        notes
            .insert(alice.id, &new_note(&format!("メモ {i}"), ""))
            .await
            .unwrap();
    }
    notes
        .insert(alice.id, &new_note("100% 本気", "割引の_計算"))
        .await
        .unwrap();
    notes
        .insert(bob.id, &new_note("bob のメモ", ""))
        .await
        .unwrap();

    // キーワード無し: 1ページ目は 20 件、全体は 22 件、2 ページ
    let page1 = notes
        .search(alice.id, &NoteQuery::new(None, None))
        .await
        .unwrap();
    assert_eq!(page1.notes.len(), PER_PAGE as usize);
    assert_eq!(page1.total_count, 22);
    assert_eq!(page1.total_pages(), 2);
    assert!(page1.notes.iter().all(|n| n.owner == alice.id));

    let page2 = notes
        .search(alice.id, &NoteQuery::new(None, Some(2)))
        .await
        .unwrap();
    assert_eq!(page2.notes.len(), 2);

    // キーワード検索（タイトルにも本文にも当たる）
    let found = notes
        .search(alice.id, &NoteQuery::new(Some("メモ 2"), None))
        .await
        .unwrap();
    // "メモ 2" と "メモ 20" と "メモ 21"
    assert_eq!(found.total_count, 3);

    // % や _ は「ただの文字」として検索される
    let percent = notes
        .search(alice.id, &NoteQuery::new(Some("100%"), None))
        .await
        .unwrap();
    assert_eq!(percent.total_count, 1);
    let underscore = notes
        .search(alice.id, &NoteQuery::new(Some("_計算"), None))
        .await
        .unwrap();
    assert_eq!(underscore.total_count, 1);
}

#[tokio::test]
async fn sessions_expire() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let sessions = PgSessionRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;

    let now = SystemTime::now();
    let hash = TokenHash::new([7; 32]);
    sessions
        .create(&hash, alice.id, now + Duration::from_secs(60))
        .await
        .unwrap();

    // 期限内なら見つかる
    let user = sessions.find_user(&hash, now).await.unwrap();
    assert_eq!(user.map(|u| u.id), Some(alice.id));

    // 期限を過ぎた時刻で探すと見つからない
    let later = now + Duration::from_secs(120);
    assert!(sessions.find_user(&hash, later).await.unwrap().is_none());

    // 期限切れの掃除
    assert_eq!(sessions.delete_expired(later).await.unwrap(), 1);
    assert!(sessions.find_user(&hash, now).await.unwrap().is_none());
}

#[tokio::test]
async fn deleting_a_session_logs_out() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let sessions = PgSessionRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;

    let now = SystemTime::now();
    let hash = TokenHash::new([9; 32]);
    sessions
        .create(&hash, alice.id, now + Duration::from_secs(60))
        .await
        .unwrap();
    sessions.delete(&hash).await.unwrap();
    assert!(sessions.find_user(&hash, now).await.unwrap().is_none());
}

#[tokio::test]
async fn note_dates_are_japan_time_strings() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("日時", "")).await.unwrap();
    // 「2026-12-19 10:15:30」の形（19 文字）
    assert_eq!(note.created_at.len(), 19);
    assert_eq!(&note.created_at[4..5], "-");
    assert_eq!(&note.created_at[13..14], ":");
}

#[tokio::test]
async fn images_belong_to_the_owner_of_the_note() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let images = PgImageRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let bob = create_user(&users, "TEST\\bob").await;
    let note = notes.insert(alice.id, &new_note("写真", "")).await.unwrap();

    let saved = images.insert(alice.id, note.id, &new_image("cat.jpg")).await.unwrap();
    assert_eq!(saved.file_name, "cat.jpg");
    assert_eq!(saved.stored_bytes, 300);
    assert_eq!((saved.width, saved.height), (40, 30));

    // 画像を足すと、ノートの version も上がる（編集の画面と食い違いを見つけられる）
    assert_eq!(notes.find(alice.id, note.id).await.unwrap().unwrap().version, 2);

    // 持ち主は一覧も中身も読める
    assert_eq!(images.list(alice.id, note.id).await.unwrap().len(), 1);
    let full = images.bytes(alice.id, note.id, saved.id, false).await.unwrap().unwrap();
    assert_eq!(full.content_type, "image/webp");
    assert_eq!(full.bytes.len(), 300);
    let thumb = images.bytes(alice.id, note.id, saved.id, true).await.unwrap().unwrap();
    assert_eq!(thumb.bytes.len(), 30);

    // 他人からは、無いのと同じに見える
    assert!(images.list(bob.id, note.id).await.unwrap().is_empty());
    assert!(images.bytes(bob.id, note.id, saved.id, false).await.unwrap().is_none());
    assert!(matches!(
        images.insert(bob.id, note.id, &new_image("x.png")).await,
        Err(RepoError::NotFound)
    ));
    assert!(matches!(
        images.delete(bob.id, note.id, saved.id).await,
        Err(RepoError::NotFound)
    ));

    // 持ち主は消せる
    images.delete(alice.id, note.id, saved.id).await.unwrap();
    assert!(images.list(alice.id, note.id).await.unwrap().is_empty());
}

#[tokio::test]
async fn too_many_images_are_refused() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let images = PgImageRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("たくさん", "")).await.unwrap();
    for i in 0..MAX_IMAGES_PER_NOTE {
        images.insert(alice.id, note.id, &new_image(&format!("{i}.png"))).await.unwrap();
    }
    assert!(matches!(
        images.insert(alice.id, note.id, &new_image("over.png")).await,
        Err(RepoError::TooMany(_))
    ));
}

#[tokio::test]
async fn deleting_a_note_deletes_its_images() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let images = PgImageRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("消す", "")).await.unwrap();
    images.insert(alice.id, note.id, &new_image("a.png")).await.unwrap();
    notes.delete(alice.id, note.id).await.unwrap();

    let client = test.db.client().await.unwrap();
    let left: i64 = client
        .query_one("SELECT COUNT(*) FROM note_images", &[])
        .await
        .unwrap()
        .get(0);
    assert_eq!(left, 0);
}

#[tokio::test]
async fn image_columns_are_not_compressed_again() {
    let test = common::test_db().await;
    let client = test.db.client().await.unwrap();
    // attstorage: 'e' = EXTERNAL（表の外にしまうが、圧縮しない）
    let rows = client
        .query(
            "SELECT attname, attstorage::text FROM pg_attribute
              WHERE attrelid = 'note_images'::regclass AND attname IN ('data', 'thumb')
              ORDER BY attname",
            &[],
        )
        .await
        .unwrap();
    let storage: Vec<(String, String)> = rows.iter().map(|r| (r.get(0), r.get(1))).collect();
    assert_eq!(
        storage,
        vec![("data".to_string(), "e".to_string()), ("thumb".to_string(), "e".to_string())]
    );
}
