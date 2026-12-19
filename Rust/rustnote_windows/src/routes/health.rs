//! GET /health : 動いているかの確認（見張りの仕組みや、運用の担当が使う）。
//!
//! DB に `SELECT 1` を問い合わせ、成功なら 200 {"status":"ok"}、
//! 失敗なら 503 {"status":"unavailable"} を返す。

use serde::Serialize;
use topcoat::{
    Result,
    context::Cx,
    router::{StatusCode, content::Json, route},
};

use crate::error::with_causes;
use crate::state::app_state;

#[derive(Serialize)]
pub struct Health {
    status: &'static str,
}

#[route(GET)]
pub async fn health(cx: &Cx) -> Result<(StatusCode, Json<Health>)> {
    match app_state(cx).db.ping().await {
        Ok(()) => Ok((StatusCode::OK, Json(Health { status: "ok" }))),
        Err(error) => {
            // 原因まで書く（「借りられません」だけでは、DB が止まっているのか、パスワードが違うのかが分からない）
            eprintln!("[error] ヘルスチェックで DB に接続できません: {}", with_causes(&error));
            Ok((
                StatusCode::SERVICE_UNAVAILABLE,
                Json(Health {
                    status: "unavailable",
                }),
            ))
        }
    }
}
