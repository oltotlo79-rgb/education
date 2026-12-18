//! 同じ型の値を、2つ登録した（本番の DB と、控えの DB）
use topcoat::{
    Result,
    context::{Cx, context},
    router::{module_router, page},
    view::{View, view},
};

struct Database {
    url: String,
}

/// GET /: 借りた Database の url を表示する
#[page]
async fn home(cx: &Cx) -> Result<impl View> {
    let db = context::<Database>(cx);
    Ok(view! { <p>"使っている DB: " (&db.url)</p> })
}

#[tokio::main]
async fn main() {
    let router = module_router!()
        .with(Database { url: "file:main.db".to_string() })
        .with(Database { url: "file:replica.db".to_string() })
        .build();
    topcoat::start(router).await.expect("起動できません");
}
