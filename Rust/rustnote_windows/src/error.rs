//! エラーの分類。
//!
//! - `RepoError` … DB の層で起きる失敗（一意制約違反・version の食い違い・接続の失敗など）
//! - `AppError`  … 利用者への返事を決めるための分類。HTTP のステータスコードに対応する
//!
//! | AppError | ステータス | 起きる場面 |
//! |---|---|---|
//! | `InvalidTitle` など入力の検証エラー | 400 | 空のタイトル、画像として読めないファイル |
//! | `Unauthorized` | 401 | ログインしていない（通常はログイン画面へのリダイレクトで扱う） |
//! | `Forbidden` | 403 | Windows のログインは通ったが、使ってよいグループに入っていない |
//! | `NotFound` | 404 | 存在しないノート、**他人のノート**（あること自体を隠す） |
//! | `Conflict` | 409 | ほかの画面で先に更新された |
//! | `TooLarge` | 413 | 大きすぎる画像、1つのノートに付けられる数を超えた |
//! | `Internal` | 500 | DB の故障など。画面には詳細を出さず、ログに原因を書く |

use thiserror::Error;
use topcoat::router::StatusCode;

use crate::domain::{BodyError, TitleError};
use crate::images::ImageError;

/// いろいろな種類のエラーをまとめて入れる箱（Internal の中身に使う）
pub type BoxError = Box<dyn std::error::Error + Send + Sync>;

// ---------------------------------------------------------------------------
// DB の層のエラー
// ---------------------------------------------------------------------------

#[derive(Debug, Error)]
pub enum RepoError {
    #[error("一意制約に違反しました: {0}")]
    UniqueViolation(String),
    #[error("version が一致しません（ほかの更新が先に保存されました）")]
    VersionMismatch,
    #[error("対象のデータが見つかりません")]
    NotFound,
    #[error("1つのノートに付けられるのは {0} 個までです")]
    TooMany(i64),
    #[error("DB の値を読み取れません: {0}")]
    InvalidData(String),
    #[error("DB の操作に失敗しました")]
    Database(#[source] tokio_postgres::Error),
    #[error("DB への接続を借りられません")]
    Pool(#[source] deadpool_postgres::PoolError),
}

// PostgreSQL のエラーを RepoError に変換する。
// PostgreSQL は、エラーの種類を 5 文字の番号（SQLSTATE）で知らせてくれる。
// 一意制約の違反は 23505（SqlState::UNIQUE_VIOLATION）なので、文言ではなく番号で見分ける。
impl From<tokio_postgres::Error> for RepoError {
    fn from(error: tokio_postgres::Error) -> Self {
        if error.code() == Some(&tokio_postgres::error::SqlState::UNIQUE_VIOLATION) {
            RepoError::UniqueViolation(error.to_string())
        } else {
            RepoError::Database(error)
        }
    }
}

// 接続の貸し出し所（プール）から接続を借りられなかったとき
impl From<deadpool_postgres::PoolError> for RepoError {
    fn from(error: deadpool_postgres::PoolError) -> Self {
        RepoError::Pool(error)
    }
}

// ---------------------------------------------------------------------------
// アプリの層のエラー
// ---------------------------------------------------------------------------

#[derive(Debug, Error)]
pub enum AppError {
    #[error(transparent)]
    InvalidTitle(#[from] TitleError),
    #[error(transparent)]
    InvalidBody(#[from] BodyError),
    #[error(transparent)]
    InvalidImage(#[from] ImageError),
    #[error("ログインしてください")]
    Unauthorized,
    #[error("このアプリを使う許可がありません（決められたグループに入っていません）")]
    Forbidden,
    #[error("ページが見つかりません")]
    NotFound,
    #[error("{0}")]
    TooLarge(String),
    #[error("ほかの画面で先に更新されました。読み込み直してください")]
    Conflict,
    #[error("サーバーの中でエラーが起きました")]
    Internal(#[source] BoxError),
}

// DB の失敗を、利用者への返事の分類に変換する
impl From<RepoError> for AppError {
    fn from(error: RepoError) -> Self {
        match error {
            RepoError::VersionMismatch => AppError::Conflict,
            RepoError::NotFound => AppError::NotFound,
            RepoError::TooMany(max) => {
                AppError::TooLarge(format!("1つのノートに付けられる画像は {max} 枚までです"))
            }
            other => AppError::Internal(Box::new(other)),
        }
    }
}

impl AppError {
    /// 想定外の失敗を Internal に包む
    pub fn internal(error: impl Into<BoxError>) -> AppError {
        AppError::Internal(error.into())
    }

    /// HTTP のステータスコード
    pub fn status_code(&self) -> StatusCode {
        match self {
            AppError::InvalidTitle(_) | AppError::InvalidBody(_) => StatusCode::BAD_REQUEST,
            // 大きすぎる画像は 413、読めない画像は 400
            AppError::InvalidImage(error) if error.is_too_large() => StatusCode::PAYLOAD_TOO_LARGE,
            AppError::InvalidImage(_) => StatusCode::BAD_REQUEST,
            AppError::Unauthorized => StatusCode::UNAUTHORIZED,
            AppError::Forbidden => StatusCode::FORBIDDEN,
            AppError::NotFound => StatusCode::NOT_FOUND,
            AppError::Conflict => StatusCode::CONFLICT,
            AppError::TooLarge(_) => StatusCode::PAYLOAD_TOO_LARGE,
            AppError::Internal(_) => StatusCode::INTERNAL_SERVER_ERROR,
        }
    }

    /// 画面に出してよい文章（500 のときは中身を隠す）
    pub fn public_message(&self) -> String {
        match self {
            AppError::Internal(_) => "時間をおいてもう一度お試しください".to_string(),
            other => other.to_string(),
        }
    }
}

/// エラーの文に、その原因（source）の文を「: 」でつなげて 1 行にする（ログ用）。
/// 例: 「DB への接続を借りられません: Error occurred while creating a new object: error connecting to server」。
/// 部品によっては、自分の文の中に原因の文も入れているので、もう入っている文はつなげない
pub fn with_causes(error: &(dyn std::error::Error + 'static)) -> String {
    let mut text = error.to_string();
    let mut source = error.source();
    while let Some(cause) = source {
        let cause_text = cause.to_string();
        if !text.contains(&cause_text) {
            text.push_str(": ");
            text.push_str(&cause_text);
        }
        source = cause.source();
    }
    text
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn with_causes_shows_the_reason_behind_the_message() {
        let error = RepoError::Pool(deadpool_postgres::PoolError::Timeout(
            deadpool_postgres::TimeoutType::Create,
        ));
        assert_eq!(
            with_causes(&error),
            "DB への接続を借りられません: Timeout occurred while creating a new object"
        );
    }

    /// 自分の文の中に原因の文も入れる部品があるので、同じ文は 2 回つなげない
    #[test]
    fn with_causes_does_not_repeat_a_cause_already_in_the_text() {
        #[derive(Debug, Error)]
        #[error("つなげません: {0}")]
        struct Outer(#[source] std::io::Error);
        let error = Outer(std::io::Error::other("接続を拒否されました"));
        assert_eq!(with_causes(&error), "つなげません: 接続を拒否されました");
    }

    #[test]
    fn repo_errors_map_to_app_errors() {
        assert!(matches!(
            AppError::from(RepoError::VersionMismatch),
            AppError::Conflict
        ));
        assert!(matches!(
            AppError::from(RepoError::NotFound),
            AppError::NotFound
        ));
        assert!(matches!(
            AppError::from(RepoError::InvalidData("x".to_string())),
            AppError::Internal(_)
        ));
    }

    #[test]
    fn status_codes_and_public_messages() {
        assert_eq!(
            AppError::from(TitleError::Empty).status_code(),
            StatusCode::BAD_REQUEST
        );
        assert_eq!(AppError::NotFound.status_code(), StatusCode::NOT_FOUND);
        assert_eq!(AppError::Conflict.status_code(), StatusCode::CONFLICT);
        let internal = AppError::internal("disk full");
        assert_eq!(internal.status_code(), StatusCode::INTERNAL_SERVER_ERROR);
        // 500 のときは原因（disk full）を利用者に見せない
        assert!(!internal.public_message().contains("disk full"));
    }
}
