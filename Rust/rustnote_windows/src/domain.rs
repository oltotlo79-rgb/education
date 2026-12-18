//! ドメイン（アプリが扱う「もの」）の型。
//!
//! 外から来た文字列（フォーム・URL・DB の値）は、ここの `parse` / `new` を通して
//! 検査済みの型に変える。中身は private なので、検査を通らずに作る方法はない。
//! 「`NoteTitle` 型の値がある」＝「1〜80 文字の検査に合格した」が必ず成り立つ。

use std::fmt;
use std::str::FromStr;

use thiserror::Error;

// ---------------------------------------------------------------------------
// アプリ全体の定数
// ---------------------------------------------------------------------------

/// タイトルの最大文字数（chars().count() で数える。SQLite の length() と同じ）
pub const MAX_TITLE_CHARS: usize = 80;
/// 本文の最大文字数
pub const MAX_BODY_CHARS: usize = 10_000;
/// Windows のアカウント名（「ドメイン\\ユーザー名」）の最大文字数。
/// ドメイン名（NetBIOS 名）は 15 文字まで、ユーザー名（sAMAccountName）は 20 文字までなので、
/// 余裕を見て 100 文字にしている
pub const MAX_ACCOUNT_CHARS: usize = 100;
/// 一覧の1ページに表示するノートの数
pub const PER_PAGE: u32 = 20;
/// 検索キーワードの最大文字数（長すぎる入力で DB に負担をかけないため）
pub const MAX_KEYWORD_CHARS: usize = 100;
/// 1つのノートに付けられる画像の数の上限
pub const MAX_IMAGES_PER_NOTE: i64 = 10;
/// 画像のファイル名として保存する最大文字数（長い名前は切り詰める）
pub const MAX_FILE_NAME_CHARS: usize = 200;

// ---------------------------------------------------------------------------
// ID（UserId / NoteId / ImageId）: 中身は同じ i64 でも、取り違えるとコンパイルエラーになる
// ---------------------------------------------------------------------------

/// ID が不正だった理由
#[derive(Debug, Clone, Copy, PartialEq, Eq, Error)]
pub enum IdError {
    #[error("ID は数字で指定してください")]
    NotANumber,
    #[error("ID は 1 以上の数です")]
    NotPositive,
}

/// ユーザーの ID（users.id）
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct UserId(i64);

impl UserId {
    /// 1 以上の数だけを受け付ける
    pub fn new(value: i64) -> Result<UserId, IdError> {
        if value <= 0 {
            return Err(IdError::NotPositive);
        }
        Ok(UserId(value))
    }

    /// 中身の数を取り出す（DB に渡すときに使う）
    pub fn get(self) -> i64 {
        self.0
    }
}

impl fmt::Display for UserId {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}

/// ノートの ID（notes.id）。URL の `/notes/{id}` から作る
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct NoteId(i64);

impl NoteId {
    /// 1 以上の数だけを受け付ける
    pub fn new(value: i64) -> Result<NoteId, IdError> {
        if value <= 0 {
            return Err(IdError::NotPositive);
        }
        Ok(NoteId(value))
    }

    /// 中身の数を取り出す（DB に渡すときに使う）
    pub fn get(self) -> i64 {
        self.0
    }
}

// "42".parse::<NoteId>() と書けるようにする。
// Topcoat の module_param! もこの FromStr を使って URL の {id} を NoteId に変える。
impl FromStr for NoteId {
    type Err = IdError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let value: i64 = s.parse().map_err(|_| IdError::NotANumber)?;
        NoteId::new(value)
    }
}

// href! で URL を組み立てるときに使う（/notes/42 の 42 の部分）
impl fmt::Display for NoteId {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}

/// 画像の ID（note_images.id）。URL の `/notes/{id}/images/{image_id}` から作る
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct ImageId(i64);

impl ImageId {
    /// 1 以上の数だけを受け付ける
    pub fn new(value: i64) -> Result<ImageId, IdError> {
        if value <= 0 {
            return Err(IdError::NotPositive);
        }
        Ok(ImageId(value))
    }

    /// 中身の数を取り出す（DB に渡すときに使う）
    pub fn get(self) -> i64 {
        self.0
    }
}

// NoteId と同じく、module_param! が URL の {image_id} を ImageId に変えるときに使う
impl FromStr for ImageId {
    type Err = IdError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let value: i64 = s.parse().map_err(|_| IdError::NotANumber)?;
        ImageId::new(value)
    }
}

impl fmt::Display for ImageId {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}

// ---------------------------------------------------------------------------
// Windows のアカウント名
// ---------------------------------------------------------------------------

/// Windows のアカウント名が不正だった理由
#[derive(Debug, Clone, Copy, PartialEq, Eq, Error)]
pub enum AccountError {
    #[error("アカウント名が空です")]
    Empty,
    #[error("アカウント名は「ドメイン\\ユーザー名」の形で受け取ります")]
    NoDomain,
    #[error("アカウント名は{max}文字以内です")]
    TooLong { max: usize },
}

/// 検査済みの Windows のアカウント名（例: `CORP\taro.yamada`）。
///
/// Windows の認証（SSPI）が教えてくれる名前を、そのまま入れる。
/// Windows はアカウント名の大文字と小文字を区別しない（`CORP\Taro` と `corp\taro` は同じ人）。
/// そのため DB で探すときは、小文字にそろえた `key()` を使う。
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct WindowsAccount(String);

impl WindowsAccount {
    /// 「ドメイン\ユーザー名」の形かを確かめて、WindowsAccount を作る
    pub fn parse(input: &str) -> Result<WindowsAccount, AccountError> {
        let trimmed = input.trim();
        if trimmed.is_empty() {
            return Err(AccountError::Empty);
        }
        if trimmed.chars().count() > MAX_ACCOUNT_CHARS {
            return Err(AccountError::TooLong {
                max: MAX_ACCOUNT_CHARS,
            });
        }
        // 「\」の前（ドメイン）と後ろ（ユーザー名）が、どちらも空でないこと
        match trimmed.split_once('\\') {
            Some((domain, user)) if !domain.is_empty() && !user.is_empty() => {
                Ok(WindowsAccount(trimmed.to_string()))
            }
            _ => Err(AccountError::NoDomain),
        }
    }

    /// 表示用の名前（Windows が教えてくれた大文字・小文字のまま）
    pub fn as_str(&self) -> &str {
        &self.0
    }

    /// 「\」の後ろのユーザー名（画面の右上に出す短い名前）
    pub fn user_name(&self) -> &str {
        self.0.split_once('\\').map_or(self.0.as_str(), |(_, user)| user)
    }

    /// DB で探すときの鍵。大文字と小文字の違いをなくすため、小文字にそろえる
    pub fn key(&self) -> String {
        self.0.to_lowercase()
    }
}

impl fmt::Display for WindowsAccount {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}

// ---------------------------------------------------------------------------
// ノートのタイトルと本文
// ---------------------------------------------------------------------------

/// タイトルが不正だった理由
#[derive(Debug, Clone, Copy, PartialEq, Eq, Error)]
pub enum TitleError {
    #[error("タイトルを入力してください")]
    Empty,
    #[error("タイトルは{max}文字以内にしてください（現在{len}文字）")]
    TooLong { len: usize, max: usize },
}

/// 検査済みのタイトル（前後の空白を除いて 1〜80 文字）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NoteTitle(String);

impl NoteTitle {
    pub const MAX_CHARS: usize = MAX_TITLE_CHARS;

    /// 文字列を検査し、合格したときだけ NoteTitle を返す
    pub fn parse(input: &str) -> Result<NoteTitle, TitleError> {
        let trimmed = input.trim();
        // 文字数は chars().count() で数える（len() はバイト数なので日本語で狂う）
        let len = trimmed.chars().count();
        if len == 0 {
            return Err(TitleError::Empty);
        }
        if len > Self::MAX_CHARS {
            return Err(TitleError::TooLong {
                len,
                max: Self::MAX_CHARS,
            });
        }
        Ok(NoteTitle(trimmed.to_string()))
    }

    pub fn as_str(&self) -> &str {
        &self.0
    }
}

impl fmt::Display for NoteTitle {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}

/// 本文が不正だった理由
#[derive(Debug, Clone, Copy, PartialEq, Eq, Error)]
pub enum BodyError {
    #[error("本文は{max}文字以内にしてください（現在{len}文字）")]
    TooLong { len: usize, max: usize },
}

/// 検査済みの本文（空でもよい。最大 10,000 文字）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NoteBody(String);

impl NoteBody {
    pub const MAX_CHARS: usize = MAX_BODY_CHARS;

    pub fn parse(input: &str) -> Result<NoteBody, BodyError> {
        // ブラウザのフォームは改行を \r\n で送ってくるので \n にそろえる
        let normalized = input.replace("\r\n", "\n");
        let len = normalized.chars().count();
        if len > Self::MAX_CHARS {
            return Err(BodyError::TooLong {
                len,
                max: Self::MAX_CHARS,
            });
        }
        Ok(NoteBody(normalized))
    }

    pub fn as_str(&self) -> &str {
        &self.0
    }
}

// ---------------------------------------------------------------------------
// ユーザーとノート
// ---------------------------------------------------------------------------

/// ログインできるユーザー（Windows のアカウントと結び付いている）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct User {
    pub id: UserId,
    pub account: WindowsAccount,
}

/// DB から読んだノート
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Note {
    pub id: NoteId,
    /// 持ち主（notes.user_id）
    pub owner: UserId,
    pub title: String,
    pub body: String,
    pub done: bool,
    /// 楽観的ロック用の番号。更新のたびに 1 増える
    pub version: i64,
    /// 作成日時（日本時間、'YYYY-MM-DD HH:MM:SS'）
    pub created_at: String,
    /// 最終更新日時（日本時間、'YYYY-MM-DD HH:MM:SS'）
    pub updated_at: String,
}

/// ノートに付いた画像の情報（中身のバイト列は含めない。画面に一覧を出すときに使う）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NoteImage {
    pub id: ImageId,
    pub note_id: NoteId,
    /// 利用者のパソコンでのファイル名（表示用）
    pub file_name: String,
    /// 保存した画像の幅と高さ（ピクセル）
    pub width: i32,
    pub height: i32,
    /// 受け取ったときの大きさ（バイト）
    pub original_bytes: i32,
    /// 圧縮して保存した大きさ（バイト。data の長さ）
    pub stored_bytes: i64,
    /// 追加した日時（日本時間、'YYYY-MM-DD HH:MM:SS'）
    pub created_at: String,
}

/// 新しく保存する画像（圧縮した後のもの）
#[derive(Debug, Clone)]
pub struct NewImage {
    pub file_name: String,
    pub original_bytes: usize,
    pub compressed: crate::images::Compressed,
}

/// ブラウザに送る画像の中身
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct ImageBytes {
    pub content_type: String,
    pub bytes: Vec<u8>,
}

/// ファイル名を、表示してよい形にする。
/// フォルダの部分（C:\Users\...\ など）を取り除き、長すぎる名前は切り詰める
pub fn clean_file_name(raw: &str) -> String {
    let base = raw.rsplit(['\\', '/']).next().unwrap_or("").trim();
    let name: String = base
        .chars()
        .filter(|c| !c.is_control())
        .take(MAX_FILE_NAME_CHARS)
        .collect();
    if name.is_empty() { "image".to_string() } else { name }
}

/// 作成・編集フォームの入力を検査したもの（タイトルと本文のセット）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NewNote {
    pub title: NoteTitle,
    pub body: NoteBody,
}

/// 作成・編集フォームの検査で見つかった問題（項目ごと）
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct NoteInputErrors {
    pub title: Option<TitleError>,
    pub body: Option<BodyError>,
}

impl NewNote {
    /// タイトルと本文をまとめて検査する。
    /// 両方の問題を一度に画面へ出せるよう、最初の失敗で止めずに全部集める。
    pub fn parse(title: &str, body: &str) -> Result<NewNote, NoteInputErrors> {
        match (NoteTitle::parse(title), NoteBody::parse(body)) {
            (Ok(title), Ok(body)) => Ok(NewNote { title, body }),
            (title, body) => Err(NoteInputErrors {
                title: title.err(),
                body: body.err(),
            }),
        }
    }
}

// ---------------------------------------------------------------------------
// 一覧の検索条件とページ送り
// ---------------------------------------------------------------------------

/// 一覧の検索条件（キーワードとページ番号）
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NoteQuery {
    /// 検索キーワード。空なら None（すべて表示）
    pub keyword: Option<String>,
    /// 1 から始まるページ番号
    pub page: u32,
}

impl NoteQuery {
    /// URL の ?q= と ?page= から作る。空白だけのキーワードは無いのと同じに扱う
    pub fn new(keyword: Option<&str>, page: Option<u32>) -> NoteQuery {
        let keyword = keyword
            .map(str::trim)
            .filter(|k| !k.is_empty())
            .map(|k| k.chars().take(MAX_KEYWORD_CHARS).collect());
        NoteQuery {
            keyword,
            page: page.unwrap_or(1).max(1),
        }
    }

    /// SQL の OFFSET（何件読み飛ばすか）
    pub fn offset(&self) -> u64 {
        u64::from(self.page - 1) * u64::from(PER_PAGE)
    }
}

/// 一覧の1ページ分の結果
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct NotePage {
    pub notes: Vec<Note>,
    /// 今のページ番号（1 から）
    pub page: u32,
    /// 条件に合うノートの総数
    pub total_count: u64,
}

impl NotePage {
    /// 全部で何ページあるか（0 件でも 1 ページと数える）
    pub fn total_pages(&self) -> u32 {
        let pages = self.total_count.div_ceil(u64::from(PER_PAGE)).max(1);
        u32::try_from(pages).unwrap_or(u32::MAX)
    }

    pub fn has_prev(&self) -> bool {
        self.page > 1
    }

    pub fn has_next(&self) -> bool {
        self.page < self.total_pages()
    }
}

// ---------------------------------------------------------------------------
// ユニットテスト（cargo test で実行される）
// ---------------------------------------------------------------------------

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn note_title_is_trimmed() {
        let title = NoteTitle::parse("  買い物  ").unwrap();
        assert_eq!(title.as_str(), "買い物");
    }

    #[test]
    fn note_title_rejects_empty_and_spaces() {
        assert_eq!(NoteTitle::parse(""), Err(TitleError::Empty));
        assert_eq!(NoteTitle::parse("   "), Err(TitleError::Empty));
    }

    #[test]
    fn note_title_counts_characters_not_bytes() {
        // 日本語 80 文字は 240 バイトだが、文字数では 80 なので合格
        let eighty = "あ".repeat(80);
        assert!(NoteTitle::parse(&eighty).is_ok());

        let eighty_one = "あ".repeat(81);
        assert_eq!(
            NoteTitle::parse(&eighty_one),
            Err(TitleError::TooLong { len: 81, max: 80 })
        );
    }

    #[test]
    fn note_body_normalizes_newlines_and_limits_length() {
        let body = NoteBody::parse("1行目\r\n2行目").unwrap();
        assert_eq!(body.as_str(), "1行目\n2行目");

        let too_long = "a".repeat(MAX_BODY_CHARS + 1);
        assert!(matches!(
            NoteBody::parse(&too_long),
            Err(BodyError::TooLong { .. })
        ));
    }

    #[test]
    fn new_note_collects_all_errors() {
        let too_long_body = "a".repeat(MAX_BODY_CHARS + 1);
        let errors = NewNote::parse(" ", &too_long_body).unwrap_err();
        assert_eq!(errors.title, Some(TitleError::Empty));
        assert!(errors.body.is_some());
    }

    #[test]
    fn windows_account_keeps_case_but_compares_lowercase() {
        let account = WindowsAccount::parse(" CORP\\Taro.Yamada ").unwrap();
        assert_eq!(account.as_str(), "CORP\\Taro.Yamada");
        assert_eq!(account.user_name(), "Taro.Yamada");
        assert_eq!(account.key(), "corp\\taro.yamada");
    }

    #[test]
    fn windows_account_needs_domain_and_user() {
        assert_eq!(WindowsAccount::parse(""), Err(AccountError::Empty));
        assert_eq!(WindowsAccount::parse("taro"), Err(AccountError::NoDomain));
        assert_eq!(WindowsAccount::parse("CORP\\"), Err(AccountError::NoDomain));
        assert_eq!(WindowsAccount::parse("\\taro"), Err(AccountError::NoDomain));
        let long = format!("CORP\\{}", "a".repeat(MAX_ACCOUNT_CHARS));
        assert_eq!(
            WindowsAccount::parse(&long),
            Err(AccountError::TooLong {
                max: MAX_ACCOUNT_CHARS
            })
        );
    }

    #[test]
    fn note_id_parses_only_positive_numbers() {
        assert_eq!("42".parse::<NoteId>().map(NoteId::get), Ok(42));
        assert_eq!("0".parse::<NoteId>(), Err(IdError::NotPositive));
        assert_eq!("-3".parse::<NoteId>(), Err(IdError::NotPositive));
        assert_eq!("abc".parse::<NoteId>(), Err(IdError::NotANumber));
    }

    #[test]
    fn note_query_defaults_and_offset() {
        let query = NoteQuery::new(Some("  "), None);
        assert_eq!(query.keyword, None);
        assert_eq!(query.page, 1);
        assert_eq!(query.offset(), 0);

        let query = NoteQuery::new(Some(" rust "), Some(3));
        assert_eq!(query.keyword.as_deref(), Some("rust"));
        assert_eq!(query.offset(), 40);

        // page=0 は 1 として扱う
        assert_eq!(NoteQuery::new(None, Some(0)).page, 1);
    }

    #[test]
    fn note_page_counts_pages() {
        let page = |total_count, page| NotePage {
            notes: Vec::new(),
            page,
            total_count,
        };
        assert_eq!(page(0, 1).total_pages(), 1);
        assert_eq!(page(20, 1).total_pages(), 1);
        assert_eq!(page(21, 1).total_pages(), 2);
        assert!(page(21, 1).has_next());
        assert!(!page(21, 2).has_next());
        assert!(page(21, 2).has_prev());
    }

    #[test]
    fn file_names_lose_folders_and_control_characters() {
        assert_eq!(clean_file_name("C:\\Users\\taro\\写真.jpg"), "写真.jpg");
        assert_eq!(clean_file_name("/home/taro/cat.png"), "cat.png");
        assert_eq!(clean_file_name("a\u{0}b.png"), "ab.png");
        assert_eq!(clean_file_name("   "), "image");
        assert_eq!(clean_file_name(&"x".repeat(300)).chars().count(), MAX_FILE_NAME_CHARS);
    }

    #[test]
    fn image_id_comes_from_url() {
        assert_eq!("7".parse::<ImageId>().unwrap().get(), 7);
        assert_eq!("0".parse::<ImageId>(), Err(IdError::NotPositive));
        assert_eq!("abc".parse::<ImageId>(), Err(IdError::NotANumber));
    }
}
