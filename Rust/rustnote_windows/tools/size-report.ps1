# RustNote のデータベースの大きさを、size.csv に 1 行足す（タスク スケジューラで月に一度動かす）
# 第20巻 UNIT 08 の SQL と同じ数を、表計算ソフトで開ける形（CSV）で残す
param(
    [string]$PgBin   = 'D:\PostgreSQL\19\bin',
    [int]$Port       = 5432,
    [string]$OutFile = 'D:\RustNote\logs\size.csv'
)
$ErrorActionPreference = 'Stop'
# パスワードのファイル（第18巻 UNIT 09 のバックアップと同じ物）
$env:PGPASSFILE = 'D:\PostgreSQL\backup\pgpass.conf'

$sql = "SELECT to_char(now(), 'YYYY-MM-DD'), pg_database_size('rustnote'), " +
       "(SELECT count(*) FROM note_images), " +
       "(SELECT coalesce(sum(original_bytes), 0) FROM note_images), " +
       "(SELECT coalesce(sum(octet_length(data) + octet_length(thumb)), 0) FROM note_images), " +
       "pg_total_relation_size('note_images')"
$line = & "$PgBin\psql.exe" -h localhost -p $Port -U rustnote -d rustnote -At -F ',' -c $sql
if ($LASTEXITCODE -ne 0) { throw "psql が失敗しました（終了コード $LASTEXITCODE）" }

if (-not (Test-Path $OutFile)) {
    Set-Content -Path $OutFile -Encoding UTF8 -Value 'date,db_bytes,images,original_bytes,stored_bytes,table_bytes'
}
Add-Content -Path $OutFile -Encoding UTF8 -Value $line
$line
