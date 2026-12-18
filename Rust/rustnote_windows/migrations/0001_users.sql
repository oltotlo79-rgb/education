-- 0001: ユーザーのテーブル（Windows のアカウントと結び付ける）
-- account_key は「ドメイン\ユーザー名」を小文字にそろえたもの。探すときに使い、重ならない（UNIQUE）。
-- account_name は Windows が教えてくれた大文字・小文字のまま。画面に出す。
-- パスワードは保存しない（パスワードを確かめるのは Windows の仕事）。
CREATE TABLE users (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    account_key TEXT NOT NULL UNIQUE,
    account_name TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_login_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
