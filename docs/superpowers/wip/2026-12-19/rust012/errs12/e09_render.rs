//! procedure の呼び出しを、ボタンの中ではなく、表示の式に書いてしまった
use topcoat::{
    Result,
    context::Cx,
    asset::{AssetBundle, RouterBuilderAssetExt},
    router::{RouterBuilderDiscoverExt, module_router, page},
    runtime::{RuntimeLayer, procedure},
    view::{View, view},
};

#[procedure("/api/double")]
async fn double(cx: &Cx, value: usize) -> Result<usize> {
    Ok(value * 2)
}

#[page]
async fn home(cx: &Cx) -> Result<impl View> {
    Ok(view! {
        <head>topcoat::runtime::script()</head>
        <p>"2倍: " $(double(21))</p>
    })
}

#[tokio::main]
async fn main() {
    let router = module_router!()
        .discover()
        .assets(AssetBundle::load().expect("アセットの束を読み込めません"))
        .layer(RuntimeLayer::new())
        .build();
    topcoat::start(router).await.expect("起動できません");
}
