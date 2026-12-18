-- 0004: ノートに付ける画像のテーブル
-- 画像は、別のファイル置き場ではなく、この表の中（BYTEA = バイトの並び）にしまう。
-- data は長い辺を 1600 ピクセルまでに縮めた WebP、thumb は長い辺 320 ピクセルまでの WebP。
-- 持ち主は notes.user_id で決まる（画像を探すときは notes と JOIN して持ち主を確かめる）。
CREATE TABLE note_images (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    note_id BIGINT NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
    file_name TEXT NOT NULL CHECK (char_length(file_name) BETWEEN 1 AND 200),
    content_type TEXT NOT NULL,
    width INTEGER NOT NULL CHECK (width > 0),
    height INTEGER NOT NULL CHECK (height > 0),
    original_bytes INTEGER NOT NULL CHECK (original_bytes >= 0),
    data BYTEA NOT NULL,
    thumb BYTEA NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- WebP はすでに圧縮してあるので、PostgreSQL にもう一度圧縮させない（時間の無駄になる）。
-- EXTERNAL は「大きい値は表の外（TOAST）にしまうが、圧縮はしない」という指定。
ALTER TABLE note_images ALTER COLUMN data SET STORAGE EXTERNAL;
ALTER TABLE note_images ALTER COLUMN thumb SET STORAGE EXTERNAL;

-- 「このノートの画像を古い順に」を速くするための索引
CREATE INDEX idx_note_images_note ON note_images (note_id, id);
