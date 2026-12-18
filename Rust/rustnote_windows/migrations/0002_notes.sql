-- 0002: ノートのテーブル
-- title は 1〜80 文字（char_length() は文字数を数える。Rust 側の chars().count() と同じ）。
-- done は true（完了）か false（未完了）。
-- version は楽観的ロック用の番号。更新のたびに 1 増える。
-- 日時は TIMESTAMPTZ（時差の情報つきの日時）。表示するときに日本時間に直す。
CREATE TABLE notes (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL CHECK (char_length(title) BETWEEN 1 AND 80),
    body TEXT NOT NULL DEFAULT '',
    done BOOLEAN NOT NULL DEFAULT false,
    version BIGINT NOT NULL DEFAULT 1,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 「自分のノートを新しい順に」を速くするための索引
CREATE INDEX idx_notes_user_updated ON notes (user_id, updated_at DESC, id DESC);
