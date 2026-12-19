# RustNote が動いているかを確かめ、結果を check.log に 1 行ずつ足す（タスク スケジューラで 5 分ごとに動かす）
# - /health が 200 なら ok、それ以外（503・つながらない・10 秒で返事が無い）なら NG
# - NG が 3 回続いたら（15 分）、Windows のイベント ログに「エラー」を 1 回書く（会社の見張りの仕組みが拾う）
param(
    [string]$Url = 'https://rustnote.corp.example.co.jp/health',
    [string]$LogDir = 'D:\RustNote\logs',
    [switch]$Practice   # 練習用の自己署名の証明書のときだけ付ける（curl の -k）。本番では付けない
)
$ErrorActionPreference = 'Stop'
$logFile   = Join-Path $LogDir 'check.log'
$stateFile = Join-Path $LogDir 'check.state'   # 続けて NG になった回数を覚えておくファイル

$curlArgs = @('-s', '-o', 'NUL', '-w', '%{http_code} %{time_total}', '--max-time', '10', $Url)
if ($Practice) { $curlArgs = @('-k') + $curlArgs }
$out = & curl.exe @curlArgs
$code, $seconds = "$out".Split(' ')

$fails = 0
if (Test-Path $stateFile) { $fails = [int](Get-Content $stateFile) }
if ($code -eq '200') { $fails = 0; $result = 'ok' } else { $fails += 1; $result = 'NG' }

$now = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
Add-Content -Path $logFile -Encoding UTF8 -Value "$now $result http=$code 秒=$seconds 続けてNG=$fails"
Set-Content -Path $stateFile -Value $fails

if ($fails -eq 3) {
    Write-EventLog -LogName Application -Source 'RustNote' -EventId 1001 -EntryType Error `
        -Message "RustNote の /health が 3 回続けて失敗しました（$Url、http=$code）"
}
