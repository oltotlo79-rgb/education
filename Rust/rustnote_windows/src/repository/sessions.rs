//! ログイン中のセッションの保存と検索。
//!
//! Topcoat はトークンを発行してクッキーで運ぶだけで、セッションの記録はアプリが持つ。
//! ここではトークンの SHA-256（TokenHash、32 バイト）と、ユーザー・有効期限を保存する。

use std::time::SystemTime;

use async_trait::async_trait;
use topcoat::session::TokenHash;

use super::users::row_to_user;
use crate::db::Db;
use crate::domain::{User, UserId};
use crate::error::RepoError;

/// セッションの保存先に求める約束
#[async_trait]
pub trait SessionRepository {
    /// ログインしたときに記録する
    async fn create(
        &self,
        token_hash: &TokenHash,
        user_id: UserId,
        expires_at: SystemTime,
    ) -> Result<(), RepoError>;

    /// トークンのハッシュから、ログイン中のユーザーを探す（期限切れなら None）
    async fn find_user(
        &self,
        token_hash: &TokenHash,
        now: SystemTime,
    ) -> Result<Option<User>, RepoError>;

    /// ログアウトしたときに消す
    async fn delete(&self, token_hash: &TokenHash) -> Result<(), RepoError>;

    /// 期限切れのセッションをまとめて消し、消した数を返す
    async fn delete_expired(&self, now: SystemTime) -> Result<u64, RepoError>;
}

/// PostgreSQL に保存する実装
pub struct PgSessionRepository {
    db: Db,
}

impl PgSessionRepository {
    pub fn new(db: Db) -> Self {
        Self { db }
    }
}

#[async_trait]
impl SessionRepository for PgSessionRepository {
    async fn create(
        &self,
        token_hash: &TokenHash,
        user_id: UserId,
        expires_at: SystemTime,
    ) -> Result<(), RepoError> {
        let client = self.db.client().await?;
        // TokenHash は [u8; 32] として読める。&[u8] にして BYTEA として渡す。
        // SystemTime は、そのまま TIMESTAMPTZ として渡せる
        let hash: &[u8] = &token_hash[..];
        client
            .execute(
                "INSERT INTO sessions (token_hash, user_id, expires_at) VALUES ($1, $2, $3)",
                &[&hash, &user_id.get(), &expires_at],
            )
            .await?;
        Ok(())
    }

    async fn find_user(
        &self,
        token_hash: &TokenHash,
        now: SystemTime,
    ) -> Result<Option<User>, RepoError> {
        let client = self.db.client().await?;
        let hash: &[u8] = &token_hash[..];
        let row = client
            .query_opt(
                "SELECT u.id, u.account_name
                   FROM sessions s
                   JOIN users u ON u.id = s.user_id
                  WHERE s.token_hash = $1 AND s.expires_at > $2",
                &[&hash, &now],
            )
            .await?;
        row.as_ref().map(row_to_user).transpose()
    }

    async fn delete(&self, token_hash: &TokenHash) -> Result<(), RepoError> {
        let client = self.db.client().await?;
        let hash: &[u8] = &token_hash[..];
        client
            .execute("DELETE FROM sessions WHERE token_hash = $1", &[&hash])
            .await?;
        Ok(())
    }

    async fn delete_expired(&self, now: SystemTime) -> Result<u64, RepoError> {
        let client = self.db.client().await?;
        let deleted = client
            .execute("DELETE FROM sessions WHERE expires_at <= $1", &[&now])
            .await?;
        Ok(deleted)
    }
}
