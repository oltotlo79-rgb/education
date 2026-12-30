<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 23 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版⑦ 出てきたコードと言葉の一覧</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">第17巻〜第22巻で初めて出てきた 369 個のコード・コマンドと、94 個の言葉を、内容ごとにまとめて復習する</div>
</div>

<style>
/* 一覧の表: コードの列と「初めて出てくる所」の列を広めにして、短いコードが途中で折れないようにする */
table th:first-child, table td:first-child { width: 25%; }
table td:first-child code { word-break: normal; overflow-wrap: anywhere; }
table th:last-child, table td:last-child { width: 15%; }
/* 長い表は、ページの途中から始めて、次のページへ続ける（表全体を 1 ページに収めようとして、見出しの下を空けない） */
table { page-break-inside: auto; }
</style>

# 第23巻: Windows 版⑦ 出てきたコードと言葉の一覧

## この巻について

Windows 版（第17巻〜第22巻）で**初めて出てきた**コード・コマンド・オプション・設定と、言葉を、内容ごとに並べ直した一覧です。第0巻〜第14巻の分は、付録 2（第15巻）の一覧にあります。

- **本文との関係:** どのコードも、本文の中で初めて出てくる所のすぐ下に、「**▶ ここで初めて出てくるコード**」の箱で同じ説明を載せています。この巻は、それを集めて、分類ごとに並べ直した物です。言葉は、各巻の最後の「用語ミニ辞典」から集めました。
- **「初めて出てくる所」の列:** その物が最初に出てくる巻と UNIT です。そこへ戻ると、実際にどう使ったか（実際の結果と一緒に）を読めます。
- **復習のしかた:** 1つの分類の表を上から読み、説明を見ないで「何をする物か」を言えるか、試してください。言えなかった物は、「初めて出てくる所」へ戻って、本文を読み直します。
- **HTML 版なら:** `Ctrl` ＋ `F` で、名前の一部から探せます。
- 同じ物が、あとの巻でもう一度出てくるときは、本文で「第○巻で出てきました」と書いて、説明をくり返していません。この一覧も、最初の1回だけを載せています。

## 分類の一覧

### コード・コマンド

| 分類 | 数 | 主に出てくる巻 |
|---|---|---|
| [PowerShell](#code-1) | 78 | 第17巻・第18巻・第21巻・第22巻 |
| [Windows のコマンド](#code-2) | 28 | 第17巻・第18巻・第21巻・第22巻 |
| [Windows の仕組みと設定](#code-3) | 14 | 第17巻・第18巻・第20巻・第21巻 |
| [Windows の関数（Rust から呼ぶ）](#code-4) | 12 | 第19巻・第21巻・第22巻 |
| [PostgreSQL のコマンド](#code-5) | 49 | 第18巻・第19巻・第22巻 |
| [psql の命令](#code-6) | 10 | 第18巻 |
| [SQL（PostgreSQL）](#code-7) | 57 | 第18巻・第19巻・第20巻・第22巻 |
| [PostgreSQL の設定と仕組み](#code-8) | 3 | 第18巻・第19巻・第20巻 |
| [Rust から DB を使う部品](#code-9) | 22 | 第19巻・第21巻 |
| [Rust](#code-10) | 34 | 第19巻・第20巻・第21巻・第22巻 |
| [cargo](#code-11) | 4 | 第20巻・第22巻 |
| [Topcoat・HTTP・HTML](#code-12) | 26 | 第20巻・第21巻・第22巻 |
| [画像](#code-13) | 20 | 第20巻 |
| [curl](#code-14) | 7 | 第19巻・第20巻・第21巻・第22巻 |
| [RustNote の設定](#code-15) | 5 | 第19巻・第20巻 |

### 言葉

| 分類 | 数 |
|---|---|
| [サーバーと Windows](#word-1) | 23 |
| [ネットワーク](#word-2) | 8 |
| [会社のアカウントとログイン](#word-3) | 12 |
| [証明書と HTTPS](#word-4) | 4 |
| [PostgreSQL](#word-5) | 21 |
| [Rust とアプリの部品](#word-6) | 10 |
| [画像](#word-7) | 11 |
| [運用](#word-8) | 5 |

## コード: PowerShell {: #code-1 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `(Get-Process 名前).WorkingSet64`・`.PrivateMemorySize64` | そのプログラムが使っているメモリ（バイト）。ワーキング セットは「今、実際のメモリに載っている分」、プライベートは「そのプログラムだけが使っている分」です。`Get-Process` そのものは第0巻で出てきました。 | 第17巻 UNIT 02 |
| `/1MB` | `1MB` は 1,048,576 を表します。バイトを MB に直すために割ります。 | 第17巻 UNIT 02 |
| `Measure-Object 項目 -Sum` | 流れてきた物の、決めた項目（ここでは大きさ）を合計します。`.Sum` で合計、`.Count` で数を取り出します。 | 第17巻 UNIT 02 |
| `"{0:N1}" -f 値` | 値を、3けたごとの `,` と、小数 1 けたで表します。`{0,-22}` は「22 文字の幅で、左に寄せる」です。 | 第17巻 UNIT 02 |
| `Compress-Archive -Path ファイル, フォルダ -DestinationPath 名前.zip` | ファイルやフォルダを、1つの zip にまとめます。`,` で区切って、いくつでも入れられます。 | 第17巻 UNIT 05 |
| `Format-List 項目, 項目` | 結果を、「項目 : 値」の形で、1行に1つずつ出します。長い値（指紋など）が切れずに読めます。 | 第17巻 UNIT 05 |
| `Expand-Archive` | zip ファイルを展開する（中のファイルを取り出す）コマンド。`-Path` に zip を、`-DestinationPath` に取り出す先のフォルダを書きます（`-Path` は書かなくても、最初の値が zip だと分かります）。 | 第17巻 UNIT 05 |
| `Expand-Archive … -Force` | 取り出す先に同じ名前のファイルがあっても、上書きします。 | 第17巻 UNIT 05 |
| `Get-ComputerInfo -Property 項目, 項目` | このコンピューターの情報（OS・CPU・メモリなど）のうち、決めた項目だけを出します。`CsTotalPhysicalMemory` はメモリの大きさ（バイト）です。 | 第17巻 UNIT 06 |
| `Get-Volume` | ドライブの一覧を、形（`FileSystem`）・大きさ・空き（バイト）と一緒に出します。 | 第17巻 UNIT 06 |
| `Where-Object 項目` | その項目に値があるものだけを残します。ここでは、ドライブ文字（C・D など）の無い、隠れた区画を外しています。 | 第17巻 UNIT 06 |
| `Sort-Object 項目` | 決めた項目の順に並べ替えます。 | 第17巻 UNIT 06 |
| `@{n='見出し';e={式}}` | `Format-Table` などで、計算した値の列を作ります。`n` は列の見出し、`e` は値の計算です。 | 第17巻 UNIT 06 |
| `[math]::Round(値)` | 小数を四捨五入して、整数にします。 | 第17巻 UNIT 06 |
| `Get-TimeZone` | Windows の時刻の地域（タイムゾーン）を出します。日本なら `Tokyo Standard Time` です。 | 第17巻 UNIT 06 |
| `Get-NetIPAddress -AddressFamily IPv4` | このコンピューターの IP アドレス（IPv4 の形）を、つなぎ口（`InterfaceAlias`）ごとに出します。`127.0.0.1` は、自分自身を表す決まった番号です。 | 第17巻 UNIT 06 |
| `Test-NetConnection -ComputerName 名前 -Port 番号` | その名前のコンピューターの、その番号の入口に、つなげるかを試します。`TcpTestSucceeded : True` なら、つながりました。 | 第17巻 UNIT 06 |
| `-LocalPort` | `Get-NetTCPConnection -LocalPort 5432, 5433` は、自分の側のポートが 5432 番か 5433 番の物だけに絞る指定です。カンマで区切って、いくつも書けます。 | 第18巻 UNIT 01 |
| `-ErrorAction SilentlyContinue` | エラーが起きても、赤い文字を出さずに先へ進む指定です。ここでは、該当する物が1つも無いときのエラーを出さないために使います。 | 第18巻 UNIT 01 |
| `OwningProcess` | `Get-NetTCPConnection` の結果の列の1つで、そのポートを開けているプログラムの番号（プロセス ID）です。 | 第18巻 UNIT 01 |
| <code>&#124; Out-Null</code> | コマンドの結果の表示を捨てる指定です。`New-Item` が作ったフォルダの情報を、画面に出さないために使います。 | 第18巻 UNIT 02 |
| `-Algorithm SHA256` | `Get-FileHash` で使う計算の方法を、SHA-256 にする指定です（何も書かなくても SHA-256 ですが、はっきり書いておきます）。 | 第18巻 UNIT 02 |
| `$変数 = …` | `$expected = …` のように、`$` で始まる名前に、値を入れておく（変数）書き方です。 | 第18巻 UNIT 02 |
| `.Split(" ")[0]` | 文字列を、空白のところで切り分けて（`Split`）、いちばん最初の部分（`[0]`）を取り出します。`.sha256` の中身の「指紋 ファイル名」から、指紋だけを取り出しています。 | 第18巻 UNIT 02 |
| `(…).Hash` | かっこの中のコマンドの結果から、`Hash` という項目だけを取り出す書き方です。 | 第18巻 UNIT 02 |
| `$env:Path` | 環境変数 `Path`（コマンドを探すフォルダの一覧。`;` で区切る）を読んだり書いたりする書き方。ここで書きかえた物は、この PowerShell の窓を閉じると元に戻ります。 | 第18巻 UNIT 02 |
| `[Environment]::GetEnvironmentVariable()` | Windows に保存されている環境変数を読みます。2つ目の引数が `"Machine"` ならコンピューター全体の物、`"User"` なら今の利用者の物を読みます。 | 第18巻 UNIT 02 |
| `[Environment]::SetEnvironmentVariable()` | Windows に環境変数を保存します。`"Machine"` に書くには、管理者の権限が要ります。書いた後に**新しく開いた**窓から有効になります。 | 第18巻 UNIT 02 |
| `[guid]::NewGuid()` | 世界中でほぼ重ならない、ランダムな番号（GUID）を作ります。`.ToString("N")` で、区切りの `-` が無い 32 文字（0〜9 と a〜f）にします。 | 第18巻 UNIT 03 |
| `[System.IO.File]::WriteAllText()` | 文字列を、そのままファイルに書き込みます。PowerShell の `Set-Content` と違い、文字コードを UTF-8（BOM（ファイルの先頭の目印）なし）で書くので、PowerShell 以外のプログラムでも読みやすい形になります。 | 第18巻 UNIT 03 |
| `Start-Service` | Windows サービスを起動するコマンド。止めるのは `Stop-Service`、再起動は `Restart-Service` です。 | 第18巻 UNIT 04 |
| `Get-Service` | Windows サービスの状態（動いているか：`Status`）を表示するコマンド。 | 第18巻 UNIT 04 |
| `Read-Host -AsSecureString` | 画面で文字を打ってもらい、打った文字は `*` で表示します。結果は、そのままでは読めない形（SecureString）で返ります。 | 第18巻 UNIT 06 |
| `[System.Net.NetworkCredential]::new("", …).Password` | SecureString から、ふつうの文字列を取り出す書き方です。取り出した後は、`Remove-Variable` で消しておきます。 | 第18巻 UNIT 06 |
| `Remove-Variable` | PowerShell の変数を消します。 | 第18巻 UNIT 06 |
| `Select-String -NotMatch` | 形に**合わない**行を探します。 | 第18巻 UNIT 07 |
| <code>'^\s*(#&#124;$)'</code> | 「行の始め（`^`）に空白（`\s*`）があってもよく、その後が `#` か、行の終わり（`$`）」という形。説明の行と空の行に合います。`-NotMatch` と組み合わせて、それ以外（設定の行）を取り出しています。 | 第18巻 UNIT 07 |
| `ForEach-Object { $_.Line }` | 見つかった物を1つずつ取り出し（`$_`）、行の文字（`.Line`）だけを表示します。 | 第18巻 UNIT 07 |
| `Format-Table … -AutoSize` | 結果を、指定した列だけの表にして表示します。`-AutoSize` は、列の幅を中身に合わせます。 | 第18巻 UNIT 09 |
| `$ErrorActionPreference = 'Stop'` | コマンドでエラーが起きたら、そこで止めて `catch` へ進む、という指定。既定（`'Continue'`）では、エラーを表示して次の行へ進んでしまいます。 | 第18巻 UNIT 09 |
| `$変数 = 値` | 変数（値に付ける名札）を作ります。PowerShell の変数は `$` で始めます。 | 第18巻 UNIT 09 |
| `$env:PGPASSFILE` | 環境変数 `PGPASSFILE`（パスワードのファイルの場所）を、このスクリプトの中だけ決めます。 | 第18巻 UNIT 09 |
| `Join-Path` | フォルダの名前とファイルの名前を、`\` でつなぎます。 | 第18巻 UNIT 09 |
| `Get-Date -Format 'yyyyMMdd-HHmmss'` | 今の日時を、決まった形の文字にします。`yyyy` は年、`MM` は月、`dd` は日、`HH` は時（24時間）、`mm` は分、`ss` は秒です。 | 第18巻 UNIT 09 |
| `"…$(…)…"` | `"…"` の中に `$(…)` と書くと、かっこの中の式の結果が入ります。`'`（シングルクォート）の中では、`$変数` も `$(…)` も置き換わりません。 | 第18巻 UNIT 09 |
| `function 名前($引数) { … }` | 何度も使う手順に名前を付けます（関数）。 | 第18巻 UNIT 09 |
| `Add-Content -Encoding UTF8` | ファイルの最後に、1行足します。 | 第18巻 UNIT 09 |
| `try { … } catch { … }` | `try` の中でエラーが起きたら、`catch` の中を実行します。`$_.Exception.Message` で、エラーの文を読めます。 | 第18巻 UNIT 09 |
| `& "パス\pg_dump.exe" …` | `&` は「この場所のプログラムを実行する」という印です。パスを `"` で囲んだときに要ります。 | 第18巻 UNIT 09 |
| `ForEach-Object { "$_" }` | 1行ずつ、ふつうの文字に変えます。 | 第18巻 UNIT 09 |
| `throw "…"` | わざとエラーを起こして、`catch` へ進みます。 | 第18巻 UNIT 09 |
| `-join ' '` | 何行かの文字を、空白でつないで1行にします。 | 第18巻 UNIT 09 |
| `-lt` | 「より小さい」を比べる演算子です（less than）。 | 第18巻 UNIT 09 |
| `Rename-Item -NewName` | ファイルの名前を変えます。 | 第18巻 UNIT 09 |
| `Split-Path -Leaf` | パスの、最後の部分（ファイルの名前）だけを取り出します。 | 第18巻 UNIT 09 |
| `(Get-Date).AddDays(-14)` | 今から14日前の日時です。 | 第18巻 UNIT 09 |
| `Where-Object { … }` | 条件に合う物だけを残します。`$_` は、今見ている1つです。`LastWriteTime` は、最後に書いた日時です。 | 第18巻 UNIT 09 |
| `exit 0`・`exit 1` | スクリプトを終わり、終了コードを返します。タスク スケジューラは、この数で成功（0）と失敗を見分けます。 | 第18巻 UNIT 09 |
| `New-ScheduledTaskAction` | タスク スケジューラで「何を動かすか」を作ります。`-Execute` がプログラム、`-Argument` がそれに渡す引数です。 | 第18巻 UNIT 09 |
| `New-ScheduledTaskTrigger -Daily -At 2:00` | 「いつ動かすか」を作ります。毎日 2 時です。 | 第18巻 UNIT 09 |
| `Register-ScheduledTask` | タスクを登録します。`-User 'NT AUTHORITY\SYSTEM'` で、だれもログインしていなくても動きます。 | 第18巻 UNIT 09 |
| `powershell.exe -NoProfile -ExecutionPolicy Bypass -File` | PowerShell を、個人の設定を読まずに（`-NoProfile`）、スクリプトの実行の制限を、この1回だけ外して（`-ExecutionPolicy Bypass`）、ファイルのスクリプトを動かします。 | 第18巻 UNIT 09 |
| `Stop-Service` | Windows のサービスを止めます（管理者の権限が要ります）。 | 第18巻 UNIT 10 |
| `Invoke-WebRequest -UseDefaultCredentials` | 今 Windows にログインしているアカウントで、Windows のログイン（Negotiate など）に答えながら、ページを開きます。 | 第21巻 UNIT 02 |
| `New-SelfSignedCertificate` | 自己署名の証明書（誰の印も押していない、自分で作った証明書）を作ります。`-DnsName localhost` は「この証明書は localhost という名前のサーバーの物」という意味です。 | 第21巻 UNIT 07 |
| `Cert:\CurrentUser\My` | 今のユーザーの「個人」の証明書の置き場所。フォルダのように `Cert:\` で開けます。 | 第21巻 UNIT 07 |
| `-KeyExportPolicy Exportable` | 秘密の鍵を、後でファイルに書き出してよい、という印。`.pfx` に書き出すために要ります。 | 第21巻 UNIT 07 |
| `Export-PfxCertificate` | 証明書と秘密の鍵を、パスワードで包んで `.pfx` ファイルに書き出します。 | 第21巻 UNIT 07 |
| `Get-Volume -DriveLetter C,D` | 決めたドライブ（ここでは C と D）だけを出します。 | 第22巻 UNIT 03 |
| `New-NetFirewallRule` | Windows のファイアウォール（外からの接続を通すか止めるかを決める仕組み）に、決まりを足します。`-Direction Inbound`（外から入ってくる）・`-LocalPort 443`・`-Action Allow`（通す）・`-Profile Domain`（会社のネットワークにつながっているときだけ）。 | 第22巻 UNIT 04 |
| `New-EventLog -LogName Application -Source RustNote` | Windows のイベント ログの「Application」に、`RustNote` という名前（ソース）で書けるように登録します。UNIT 06 の見張りのスクリプトが使います。最初の1回だけ、管理者で行います。 | 第22巻 UNIT 04 |
| `Select-String -Path ファイル -Pattern '探す形'` | ファイルの中から、形（正規表現）に合う行を探して、行の番号と一緒に出します。`\[` は「`[` という文字そのもの」という意味です。 | 第22巻 UNIT 05 |
| `Get-Content ファイル -Tail 20 -Wait` | ファイルの最後の 20 行を出し、その後も、書き足された行を出し続けます（Ctrl+C で終わる）。動いているサービスのログを見張るときに使います。 | 第22巻 UNIT 05 |
| `param([string]$Url = '…', [switch]$Practice)` | スクリプトが受け取る引数と、その既定値。`[switch]` は、付けたか付けないかだけの引数です。 | 第22巻 UNIT 06 |
| `& curl.exe @curlArgs` | `@配列` は、配列の中身を、1つずつの引数にして渡す書き方（スプラッティング）です。 | 第22巻 UNIT 06 |
| `$code, $seconds = "…".Split(' ')` | 空白で区切った2つの値を、2つの変数に一度に入れます。 | 第22巻 UNIT 06 |
| `Write-EventLog` | Windows のイベント ログに1件書きます。`-Source` は、UNIT 04 の `New-EventLog` で登録した名前です。 | 第22巻 UNIT 06 |
| `New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)` | 「今から始めて、5分ごとにくり返す」という、いつ動かすかの決まりを作ります。 | 第22巻 UNIT 06 |

## コード: Windows のコマンド {: #code-2 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `mstsc /v:コンピューターの名前` | リモートデスクトップの画面を開き、そのコンピューターにつなぎます。ユーザー名は、会社のアカウント（`CORP\ユーザー名` など）を入れます。 | 第17巻 UNIT 05 |
| `cmd /c ver` | 昔からある「コマンド プロンプト」に `ver`（Windows の版を出す）を打たせて、すぐ終わらせます。最後の数（ここでは `10251`）まで出るので、更新がどこまで入っているかも分かります。 | 第17巻 UNIT 06 |
| `whoami /groups` | 今ログインしている人が入っているグループを、名前・種類・SID・状態の表で出します。 | 第17巻 UNIT 06 |
| `/fo csv` | 結果を、`,` で区切った形（CSV）で出します。長い名前でも、列がずれません。 | 第17巻 UNIT 06 |
| `w32tm /query /status` | Windows の時刻合わせの様子（どこに合わせているか・最後に合わせた時刻）を出します。 | 第17巻 UNIT 06 |
| `curl.exe -L` | `-L` は「別の場所へ案内されたら（リダイレクトされたら）、そちらへついていく」指定です。配布ページは、別の場所へ案内することが多いので付けておきます。 | 第18巻 UNIT 02 |
| `curl.exe -O` | `-O`（大文字のオー）は「URL の最後の名前のまま、今いるフォルダに保存する」指定です。 | 第18巻 UNIT 02 |
| `notepad` | メモ帳で、ファイルを開くコマンド。`notepad ファイル名` と書きます。 | 第18巻 UNIT 04 |
| `icacls` | ファイルやフォルダの、読み書きの許可（アクセス許可）を見たり変えたりするコマンド。`/grant 利用者:(許可)` で許可を与えます。 | 第18巻 UNIT 04 |
| `(OI)(CI)F` | `icacls` の許可の書き方。`OI`（中のファイルにも）・`CI`（中のフォルダにも）同じ許可を引き継がせ、`F`（フル コントロール：読む・書く・消すなど全部）を与えます。 | 第18巻 UNIT 04 |
| `sc.exe failure` | サービスが止まったときに、Windows が何をするか（起動し直す・何もしない など）を決めるコマンド。`reset=` と `actions=` の後ろには、**空白を1つ**入れて値を書く決まりです（`reset= 86400`）。 | 第18巻 UNIT 04 |
| `icacls /inheritance:r` | 親のフォルダから引き継いだ許可を外します。 | 第18巻 UNIT 09 |
| `icacls /grant:r` | 許可を「足す」のではなく「置き換えて」与えます。`F` はフル コントロール、`R` は読むだけです。 | 第18巻 UNIT 09 |
| `klist` | 今のログインが持っている Kerberos のチケットの一覧を出します。ドメインの中で RustNote を開いた後なら、`HTTP/名前` のチケットがあれば Kerberos で名乗った、と分かります。 | 第21巻 UNIT 08 |
| `setspn -S SPN アカウント` | アカウントに SPN を登録します。`-S` は、同じ SPN がほかに無いかを確かめてから登録します。 | 第21巻 UNIT 08 |
| `setspn -L アカウント` | アカウントに登録されている SPN の一覧を出します。 | 第21巻 UNIT 08 |
| `robocopy コピー元 コピー先 [ファイル名]` | フォルダを写します。変わっていないファイルは飛ばします（スキップ）。 | 第22巻 UNIT 02 |
| `/MIR` | コピー先を、コピー元と同じにします（コピー元に無いファイルは、コピー先から**消します**）。古い CSS の束を残さないために使います。 | 第22巻 UNIT 02 |
| `/NP` | 何 % 写したかの表示を出しません。ログを読みやすくします。 | 第22巻 UNIT 02 |
| `/R:回数 /W:秒` | 写せなかったときに、何回・何秒ごとにやり直すか。 | 第22巻 UNIT 02 |
| `RX`・`M` | `RX` は読むと動かす（実行する）、`M` は変更（読む・書く・消す）。`F`（フル コントロール）は第18巻で出てきました。 | 第22巻 UNIT 03 |
| `sc.exe create 名前 binPath= "…"` | サービスを登録します。`binPath=` は動かすコマンド（ここでは `rustnote.exe service`）。`=` の後ろに**空白を1つ**入れる決まりです（第18巻の `sc.exe failure` と同じ）。 | 第22巻 UNIT 04 |
| `start= delayed-auto` | Windows の起動の後、少し遅れて自動で起動します（ほかの大事なサービスが先に起動できるように）。 | 第22巻 UNIT 04 |
| `obj= "NT AUTHORITY\NetworkService" password= ""` | サービスを動かすアカウント。NETWORK SERVICE にはパスワードが無いので、空にします。 | 第22巻 UNIT 04 |
| `depend= postgresql-19` | 先に起動しておいてほしいサービス。PostgreSQL のサービス（第18巻）が起動してから、RustNote を起動します。 | 第22巻 UNIT 04 |
| `sc.exe description 名前 "説明"` | サービスの画面に出る説明を決めます。 | 第22巻 UNIT 04 |
| `sc.exe failureflag 名前 1` | 「エラーで止まったと、サービス自身が報告したとき」にも、`sc.exe failure` の動き（起動し直す）を使う、という指定です。 | 第22巻 UNIT 04 |
| `certutil -p パスワード -dump ファイル.pfx` | `.pfx` の中の証明書の中身（発行者・期限など）を出します。「この日以前」が期限です。 | 第22巻 UNIT 08 |

## コード: Windows の仕組みと設定 {: #code-3 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| NTFS・exFAT | NTFS は Windows のふつうの形で、ファイルごとの許可を持てます。exFAT は USB メモリなどに使う形で、**許可を持てません**。 | 第17巻 UNIT 06 |
| `Win32_ComputerSystem` | `Get-CimInstance`（第1巻）に渡すと、コンピューターの名前・ドメイン・ドメインに入っているか（`PartOfDomain`）を出します。 | 第17巻 UNIT 06 |
| DLL | いくつものプログラムが共通で使う、部品のファイル（拡張子が `.dll`）。プログラムを起動したときに、Windows が探して読み込みます。 | 第18巻 UNIT 02 |
| `NT AUTHORITY\NetworkService` | Windows に最初からある、サービス用の利用者「NETWORK SERVICE」。パスワードが無く、画面からはログインできません。できることが少ないので、サービスを動かすのに向いています。 | 第18巻 UNIT 04 |
| `%APPDATA%` | 利用者ごとの、アプリの設定を置くフォルダ（`C:\Users\利用者\AppData\Roaming`）を表す環境変数です。PowerShell では `$env:APPDATA` と書きます。 | 第18巻 UNIT 05 |
| `%USERPROFILE%` | 今ログインしている人のフォルダ（`C:\Users\ユーザー名`）。 | 第20巻 UNIT 04 |
| SPN | Service Principal Name（サービスの名前）。名乗る相手のサーバーを表す名前で、`HTTP/サーバーの名前` の形です。Kerberos は、この名前でサーバーを探します（UNIT 08）。 | 第21巻 UNIT 04 |
| `BUILTIN\Users` | そのパソコンの「ふつうの利用者」のグループ。どの Windows にも初めからあり、SID は決まっています（`S-1-5-32-545`）。 | 第21巻 UNIT 06 |
| `.pfx` | 証明書と秘密の鍵を、パスワードで包んで1つにしたファイル。PKCS#12 とも言います。 | 第21巻 UNIT 07 |
| 指紋（Thumbprint） | 証明書の中身から計算した、40 文字の目印。同じ証明書かどうかを見分けるのに使います。 | 第21巻 UNIT 07 |
| SChannel | Windows に入っている、暗号の通信（TLS）の部品。native-tls は、Windows ではこれを使います。 | 第21巻 UNIT 07 |
| `AuthServerAllowlist` | 統合 Windows 認証を使ってよいサーバーの名前の一覧。カンマで区切って書きます（例: `rustnote.corp.example.co.jp`）。前は `AuthServerWhitelist` という名前でした。 | 第21巻 UNIT 08 |
| `network.negotiate-auth.trusted-uris` | Negotiate で名乗ってよいサイトの一覧。 | 第21巻 UNIT 08 |
| `コンピューター名$` | 名前の最後の `$` は、コンピューターのアカウント（パソコンやサーバーそのもののアカウント）を表します。 | 第21巻 UNIT 08 |

## コード: Windows の関数（Rust から呼ぶ） {: #code-4 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `os error 10061` | 「接続が拒否された」（WSAECONNREFUSED）。相手のコンピューターに届いたが、そのポートで待っているプログラムが無いときに出ます。 | 第19巻 UNIT 08 |
| `windows_sys::Win32::…` | Windows の関数・定数・型を、Rust から呼べる形にした物。`Cargo.toml` の `features`（第1巻）に、使う分野（`Win32_Security_Authentication_Identity` など）を書いた物だけが使えます。RustNote の `Cargo.toml` は、第19巻 UNIT 02 に全部載せました。 | 第21巻 UNIT 03 |
| `AcceptSecurityContext` | サーバーの側で、相手から届いた名乗りのデータを確かめ、続きが要れば返すデータを作ります。 | 第21巻 UNIT 03 |
| `SecHandle` | SSPI の中の、資格ややり取りを指す番号の組。 | 第21巻 UNIT 03 |
| `QueryContextAttributesW` | 終わったやり取りについて、情報（ここでは、相手の名前）を聞きます。最後の `W` は「文字を UTF-16 で扱う版」という意味です。 | 第21巻 UNIT 03 |
| `FreeContextBuffer` | SSPI が用意したメモリを、SSPI に返します。返さないと、少しずつメモリが減っていきます。 | 第21巻 UNIT 03 |
| `InitializeSecurityContextW` | 名乗る側（ブラウザの側）で、名乗りのデータを作ります。サーバーから続きが届いたら、それを渡して、次のデータを作ります。 | 第21巻 UNIT 04 |
| `LookupAccountNameW` | アカウントやグループの名前から、SID を探します。見つからなければ、0x80070534（ERROR_NONE_MAPPED）です。 | 第21巻 UNIT 06 |
| `QuerySecurityContextToken` | 確かめが終わったやり取りから、その人の通行証（アクセストークン）を受け取ります。 | 第21巻 UNIT 06 |
| `CheckTokenMembership` | 通行証の中に、決めた SID のグループが入っているかを調べます。入っていれば、3つ目の入れ物に 0 以外が入ります。 | 第21巻 UNIT 06 |
| `CloseHandle` | Windows から借りた物（ここでは通行証）を返します。 | 第21巻 UNIT 06 |
| `SetStdHandle(STD_ERROR_HANDLE, …)` | このプログラムの「標準エラー出力」の行き先を、渡した物（ここではパイプの書く口）に替えます。 | 第22巻 UNIT 05 |

## コード: PostgreSQL のコマンド {: #code-5 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `psql --version` | `psql` の版を表示します。入れた版のプログラムが呼ばれているかを確かめるのに使います。 | 第18巻 UNIT 02 |
| `initdb` | PostgreSQL の、データの置き場所（クラスタ）を新しく作るコマンド。最初に1回だけ使います。 | 第18巻 UNIT 03 |
| `initdb -D` | 作るフォルダを指定します。フォルダが無ければ作り、あっても空でなければ止まります（大事なデータを上書きしないため）。 | 第18巻 UNIT 03 |
| `initdb -U` | 管理者（スーパーユーザー）のロールの名前を決めます。 | 第18巻 UNIT 03 |
| `initdb -E` | データベースの文字コードを決めます。`UTF8` にします。 | 第18巻 UNIT 03 |
| `--locale-provider=builtin` | 文字の並べ方・大文字と小文字の決まり（ロケール）を、PostgreSQL に組み込まれた物から選ぶ指定です。PostgreSQL 17 からある方式です。 | 第18巻 UNIT 03 |
| `--builtin-locale=C.UTF-8` | builtin の中から、`C.UTF-8`（文字の番号の順に並べる。大文字・小文字の変換は Unicode の決まりどおり）を選びます。 | 第18巻 UNIT 03 |
| `initdb -A` | つないで来た人を、どの方法で確かめるかの既定を決めます（`pg_hba.conf` に書かれる。UNIT 07）。 | 第18巻 UNIT 03 |
| `--pwfile` | 管理者のパスワードを、指定したファイルの1行目から読みます。 | 第18巻 UNIT 03 |
| `pg_ctl` | PostgreSQL のサーバーを、起動（`start`）・停止（`stop`）・再起動（`restart`）・設定の読み直し（`reload`）・状態の確認（`status`）するコマンド。 | 第18巻 UNIT 04 |
| `pg_ctl -D` | どのデータの置き場所のサーバーを操作するかを指定します。 | 第18巻 UNIT 04 |
| `pg_ctl -l` | サーバーのログを書き出すファイルを指定します。UNIT 08 でログの集め役（ログ収集）を ON にするまでは、ログはこのファイルに書かれます。 | 第18巻 UNIT 04 |
| `pg_ctl status` | サーバーが動いているかと、動いているならプログラムの番号（PID）と、起動したときのコマンドを表示します。 | 第18巻 UNIT 04 |
| `pg_isready` | 指定したホストとポートの PostgreSQL が、つなぎを受け付けているかを調べます。ロールやパスワードは要りません。見張りの仕組みや、起動を待つときに使います。 | 第18巻 UNIT 04 |
| `pg_isready -h`・`-p` | 調べる相手のホスト（`-h`）とポート（`-p`）です。 | 第18巻 UNIT 04 |
| `pg_ctl stop` | サーバーを止めます。既定は `fast`（つないでいる人の作業を取り消して、すぐに安全に止める）です。 | 第18巻 UNIT 04 |
| `pg_ctl restart` | サーバーを止めてから、もう一度起動します。つないでいたアプリは、いったん切れます。 | 第18巻 UNIT 04 |
| `pg_ctl reload` | サーバーを止めずに、設定ファイルを読み直させます。つないでいるアプリは切れません。 | 第18巻 UNIT 04 |
| `pg_ctl register` | PostgreSQL を Windows サービスとして登録します。`-N` でサービスの名前、`-U` で動かす利用者、`-D` でデータの置き場所、`-S auto` で「Windows の起動のときに自動で起動する」を指定します。 | 第18巻 UNIT 04 |
| `psql` | PostgreSQL につないで、SQL や `\` で始まる命令を打つ道具。 | 第18巻 UNIT 05 |
| `psql -h` | つなぐ相手のホスト（コンピューターの名前やアドレス）。 | 第18巻 UNIT 05 |
| `psql -p` | つなぐ相手のポートの番号。 | 第18巻 UNIT 05 |
| `psql -U` | 名乗るロールの名前。 | 第18巻 UNIT 05 |
| `psql -d` | 使うデータベースの名前。 | 第18巻 UNIT 05 |
| `psql -w` | パスワードを画面で聞かない指定。パスワードのファイルなどで渡せないときは、聞かずにエラーで止まります。自動で動かすときに、画面で止まって待ち続けるのを防げます。 | 第18巻 UNIT 05 |
| `psql -v` | psql の変数に値を入れます（`-v 名前=値`）。 | 第18巻 UNIT 06 |
| `psql -f` | SQL を書いたファイルを読んで、上から順に実行します。 | 第18巻 UNIT 06 |
| `psql -c` | 1つの命令（SQL か `\` の命令）を実行して、すぐ終わります。PowerShell から、結果だけを見たいときに便利です。 | 第18巻 UNIT 09 |
| `pg_dump` | 1つのデータベースを、ファイルに書き出す（バックアップする）道具。データベースを止めずに、ある一瞬の状態を書き出せます。 | 第18巻 UNIT 09 |
| `pg_dump -Fc` | 「カスタム形式」（PostgreSQL 専用の、圧縮された形）で書き出します。`pg_restore` で、表を選んで戻すなどができます。何も付けないと、SQL の文の並び（テキスト）になります。 | 第18巻 UNIT 09 |
| `pg_dump -f` | 書き出すファイルの名前。 | 第18巻 UNIT 09 |
| `pg_restore --list` | カスタム形式の写しに入っている物の一覧（目次）を表示します。データベースには何もしません。写しが壊れていないかの、簡単な確かめにもなります。 | 第18巻 UNIT 09 |
| `pg_restore` | `pg_dump -Fc` の写しを読んで、`-d` のデータベースに戻します。 | 第18巻 UNIT 09 |
| `pg_restore --no-owner` | 写しに書かれた「持ち主」をそのまま使わないという指定。 | 第18巻 UNIT 09 |
| `pg_restore --role=rustnote` | 戻すときに、`rustnote` として作業します。`--no-owner` と組み合わせると、戻した表の持ち主が `rustnote` になります（管理者の物にならない）。 | 第18巻 UNIT 09 |
| `pg_dumpall --globals-only` | サーバー全体のうち、ロールなど「どのデータベースにも属さない物」だけを、SQL の文の形で書き出します。 | 第18巻 UNIT 09 |
| `pg_upgrade` | メジャー版を上げるときに、古い版のデータの置き場所から、新しい版の置き場所へ、データを移す道具。**新しい版の** `pg_upgrade.exe` を使います。 | 第18巻 UNIT 10 |
| `pg_upgrade -b`・`-B` | 古い版（`-b`）と新しい版（`-B`）の、プログラムのフォルダ（`bin`）。 | 第18巻 UNIT 10 |
| `pg_upgrade -d`・`-D` | 古い版（`-d`）と新しい版（`-D`）の、データの置き場所。 | 第18巻 UNIT 10 |
| `pg_upgrade -p`・`-P` | 作業の間だけ、古い版（`-p`）と新しい版（`-P`）を起動するときのポート。ほかと重ならない番号にします。 | 第18巻 UNIT 10 |
| `pg_upgrade --check` | 移せるかどうかを確かめるだけで、何も変えません。 | 第18巻 UNIT 10 |
| `pg_ctl -o "-p 5441"` | `-o` の後ろの `"…"` は、サーバーに渡す追加の指定です。ここでは、ポートを 5441 にして起動しています。 | 第18巻 UNIT 10 |
| `vacuumdb --analyze-only` | 表の中身の「傾向」（どんな値が多いかなど。統計情報）を調べ直します。PostgreSQL は、この情報を使って、速い読み方（索引を使うかなど）を選びます。`pg_upgrade` は、この情報の一部を移さないので、移した後に作り直します。 | 第18巻 UNIT 10 |
| `vacuumdb --all` | 全部のデータベースに対して行います。 | 第18巻 UNIT 10 |
| `vacuumdb --analyze-in-stages --missing-stats-only` | 統計情報が無い所だけを、まず大まかに、次に細かく、の段階に分けて作ります。大まかな物が早くできるので、早めにアプリを動かし始められます。 | 第18巻 UNIT 10 |
| `\d 表の名前` | 表の形（列・型・索引・制約）を見せます。`d` は describe（説明する）の頭文字です。 | 第19巻 UNIT 05 |
| `psql -f ファイル` | ファイルに書いた SQL を、上から順に流します。 | 第19巻 UNIT 05 |
| `pg_ctl stop -m fast` | PostgreSQL を止めます。`-m fast` は、つながっているつなぎを待たずに切って、すぐ止める指定です（トランザクションの途中の物は取り消されます）。 | 第19巻 UNIT 08 |
| `psql -At -F ','` | `-A` は列をそろえない、`-t` は見出しと件数の行を出さない、`-F ','` は列の区切りを `,` にする、という指定です。結果が、CSV の1行の形になります。 | 第22巻 UNIT 06 |

## コード: psql の命令 {: #code-6 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `\l` | データベースの一覧（list）を表示します。名前・持ち主・文字コード・ロケール・アクセス権限が出ます。 | 第18巻 UNIT 05 |
| `\du` | ロールの一覧（describe users）を表示します。 | 第18巻 UNIT 05 |
| `\conninfo` | 今つないでいる相手（データベース・ロール・ホスト・ポートなど）を表示します。 | 第18巻 UNIT 05 |
| `\q` | psql を終わります（quit）。PowerShell に戻ります。 | 第18巻 UNIT 05 |
| `\?` | `\` で始まる命令の一覧（説明つき）を表示します。SQL の書き方の説明は `\h`（例: `\h CREATE ROLE`）です。 | 第18巻 UNIT 05 |
| `\password` | ロールのパスワードを、画面で2回聞いて決めます。打った文字は表示されず、パスワードは psql の中で scram-sha-256 の形に計算してから送られるので、ログにも残りません。 | 第18巻 UNIT 06 |
| `\l rustnote*` | `\l` の後ろに名前を書くと、その名前のデータベースだけを表示します。`*` は「後ろに何が続いてもよい」という意味です。 | 第18巻 UNIT 06 |
| `:'pw'` | SQL のファイルの中に書く、psql の変数の書き方。`-v pw=値` で渡した値が、`'値'`（文字列）として入ります。値の中の `'` なども、正しく書き直してくれます。 | 第18巻 UNIT 06 |
| `\dt+` | 表（table）の一覧を、大きさなどの詳しい情報（`+`）つきで表示します。 | 第18巻 UNIT 09 |
| `\encoding UTF8` | psql が送り受けする文字の決まりを、UTF-8 にします。SQL のファイルの先頭に書くと、そのファイルを UTF-8 として読みます。 | 第18巻 UNIT 09 |

## コード: SQL（PostgreSQL） {: #code-7 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `version()` | PostgreSQL の版と、作られた環境を文字列で返す関数です。 | 第18巻 UNIT 05 |
| `current_user` | 今つないでいるロールの名前を返します。 | 第18巻 UNIT 05 |
| `CREATE ROLE` | ロール（DB の利用者）を作ります。`LOGIN` を付けると、そのロールでつなげるようになります。付けないと、権限をまとめるための「グループ」になります。 | 第18巻 UNIT 06 |
| `CREATE DATABASE … OWNER …` | データベースを作り、持ち主（OWNER）を決めます。持ち主は、その中で表を作ったり消したりできます。 | 第18巻 UNIT 06 |
| `REVOKE CONNECT ON DATABASE … FROM PUBLIC` | 「だれでも（`PUBLIC`）このデータベースにつなげる」という許可を取り消します。持ち主と管理者は、取り消した後もつなげます。 | 第18巻 UNIT 06 |
| `CREATE ROLE … PASSWORD` | ロールを作るときに、パスワードも決めます。 | 第18巻 UNIT 06 |
| `SHOW` | PostgreSQL の設定の、今の値を表示します（`SHOW 設定の名前;`）。 | 第18巻 UNIT 07 |
| `pg_hba_file_rules` | `pg_hba.conf` を PostgreSQL がどう読んだかを、1行ずつ見せてくれる表（ビュー）。書き間違いがあると、`error` の列に理由が出ます。 | 第18巻 UNIT 07 |
| `ALTER SYSTEM SET` | サーバーの設定を変えて、`postgresql.auto.conf` に書き込みます。反映には、設定によって `reload` か `restart` が要ります。管理者だけが使えます。 | 第18巻 UNIT 08 |
| `pg_reload_conf()` | `pg_ctl reload` と同じく、設定ファイルを読み直させる関数です。psql の中から使えます。成功すると `t`（true）を返します。 | 第18巻 UNIT 08 |
| `pg_settings` | PostgreSQL のすべての設定と、今の値・単位・反映のしかた（`context`）などを見られる表（ビュー）。 | 第18巻 UNIT 08 |
| `IN (…)` | 「かっこの中のどれかに等しい」という条件。`name IN ('a', 'b')` は `name = 'a' OR name = 'b'` と同じです。 | 第18巻 UNIT 08 |
| `pg_rotate_logfile()` | ログの集め役に、今すぐ新しいファイルに切り替えさせる関数です。 | 第18巻 UNIT 08 |
| `count(*)` | 行の数を数えます。 | 第18巻 UNIT 09 |
| `sum(length(data))` | `length` は、bytea（バイトの並び）の列なら、バイト数を返します。`sum` で、全部の行の合計にします。 | 第18巻 UNIT 09 |
| `AS 名前` | 結果の列に、名前を付けます。 | 第18巻 UNIT 09 |
| `(SELECT …)` | SQL の中に、かっこで別の `SELECT` を入れられます（副問い合わせ）。ここでは、4つの数を1行に並べるために使っています。 | 第18巻 UNIT 09 |
| `DROP DATABASE` | データベースを、中身ごと消します。取り消せないので、名前をよく確かめてから打ちます。つながっている人がいると消せません。 | 第18巻 UNIT 09 |
| `BIGINT` | 大きな整数（Rust の `i64` と同じ範囲）。 | 第19巻 UNIT 05 |
| `GENERATED ALWAYS AS IDENTITY` | 行を足すたびに、PostgreSQL が 1, 2, 3, … と番号を振る列にします。SQLite の `AUTOINCREMENT` に当たります。`ALWAYS` は「アプリが番号を指定するのを許さない」という意味です。 | 第19巻 UNIT 05 |
| `BOOLEAN` | `true` か `false` だけを入れる型。Rust の `bool` と同じです。 | 第19巻 UNIT 05 |
| `TIMESTAMPTZ` | 時差の情報つきの日時（timestamp with time zone の短い書き方）。PostgreSQL の中では世界の基準の時刻（UTC）でしまい、取り出すときに好きな地域の時刻に直せます。 | 第19巻 UNIT 05 |
| `now()` | 今の日時（トランザクションが始まった時刻）。 | 第19巻 UNIT 05 |
| `char_length(…)` | 文字列の文字数を数えます（バイト数ではありません）。 | 第19巻 UNIT 05 |
| `to_regclass('表の名前')` | その名前の表があれば名前を、無ければ空（NULL）を返します。表があるかを確かめるのに使います。 | 第19巻 UNIT 05 |
| `pg_advisory_lock(番号)` | その番号の「鍵」を取ります。ほかのつなぎが同じ番号の鍵を持っていれば、返されるまで待ちます。表やデータには何もせず、アプリどうしの約束にだけ使う鍵です（advisory は「助言の」という意味）。 | 第19巻 UNIT 05 |
| `pg_advisory_unlock(番号)` | その番号の鍵を返します。 | 第19巻 UNIT 05 |
| `$1`・`$2`・`$3` | SQL の中の「値を後から入れる場所」。libSQL の `?1` に当たります。値は SQL の文字とは別に送られるので、利用者が入力した文字が SQL として動いてしまうこと（SQL インジェクション。第7巻 UNIT 07）は起きません。 | 第19巻 UNIT 06 |
| `RETURNING 列, …` | `INSERT`・`UPDATE`・`DELETE` した行の、その後の値を返してもらいます。PostgreSQL が振った番号（`id`）や、`now()` で入った日時を、もう一度 `SELECT` しなくても受け取れます。 | 第19巻 UNIT 06 |
| `日時 AT TIME ZONE 'Asia/Tokyo'` | `TIMESTAMPTZ` の日時を、日本の時刻に直します。`Asia/Tokyo` は、日本の時刻の決まった名前です。 | 第19巻 UNIT 06 |
| `to_char(日時, '書式')` | 日時を、決めた書式の文字列にします。`YYYY` は西暦4桁、`MM` は月、`DD` は日、`HH24` は 0〜23 時、`MI` は分、`SS` は秒です。 | 第19巻 UNIT 06 |
| `ILIKE` | 大文字と小文字を区別しない `LIKE`（第7巻 UNIT 02）。`rust` で `Rust` も見つかります。SQLite の `LIKE` は、英字の大文字・小文字を、もともと区別しませんでした。PostgreSQL の `LIKE` は区別するので、Turso 版と同じ動きにするために `ILIKE` を使います。 | 第19巻 UNIT 06 |
| `ESCAPE '\'` | `LIKE`・`ILIKE` の中で、`\` を「次の文字を、特別な意味ではなく、ただの文字として扱う」印にします。`100%` で検索したときの `%` が「何にでも一致する」にならないように、`escape_like` で `100\%` にしてから渡します。 | 第19巻 UNIT 06 |
| `ON CONFLICT (列) DO UPDATE SET …` | `INSERT` しようとした行が、その列の `UNIQUE`（重なってはいけない）に引っかかったら、追加の代わりに、既にある行を更新します。「追加か更新か」を1つの SQL で行うので、upsert（update と insert を合わせた言葉）と呼ばれます。 | 第19巻 UNIT 06 |
| `EXCLUDED.列` | `ON CONFLICT` の中で、「追加しようとして、はじかれた方の値」を指します。 | 第19巻 UNIT 06 |
| `CREATE SCHEMA 名前`・`DROP SCHEMA IF EXISTS 名前 CASCADE` | スキーマ（箱）を作る・消す。`CASCADE` は「中の表なども全部まとめて消す」という意味です。 | 第19巻 UNIT 07 |
| `pg_stat_activity` | 今つながっている、つなぎの一覧。`pid`（PostgreSQL の中の受付係の番号）・`state`（状態）・`wait_event_type`（何を待っているか）・`query`（今か最後に動かした SQL）などが見られます。 | 第19巻 UNIT 07 |
| `pg_locks` | 今かかっている鍵（ロック）と、鍵を待っている物の一覧。`granted` が `f`（false）なら「まだ鍵をもらえずに待っている」です。 | 第19巻 UNIT 07 |
| `pg_class` | 表や索引の一覧。`relname` が名前です。 | 第19巻 UNIT 07 |
| `left(文字, 数)` | 文字の左から、その数の文字だけを取り出します。長い SQL を短く表示するのに使いました。 | 第19巻 UNIT 07 |
| `pg_terminate_backend(pid)` | その番号のつなぎを、PostgreSQL の側から終わらせます。終わったつなぎのトランザクションは取り消され、持っていた鍵も返ります。自分と同じロールのつなぎなら、管理者でなくても終わらせられます。 | 第19巻 UNIT 07 |
| `pg_backend_pid()` | 今この SQL を送っている、自分のつなぎの番号。`pid <> pg_backend_pid()` で「自分以外」にしています。 | 第19巻 UNIT 07 |
| `ALTER TABLE 表 ALTER COLUMN 列 SET STORAGE EXTERNAL` | その列の大きな値の、しまい方を決めます。`EXTERNAL` は「大きい値は表の外（TOAST）にしまうが、圧縮はしない」です。 | 第20巻 UNIT 06 |
| `SHOW 設定の名前` | 今の設定の値を見ます。 | 第20巻 UNIT 06 |
| `octet_length(値)` | 値のバイト数（中身の大きさ）。 | 第20巻 UNIT 06 |
| `pg_column_size(値)` | その値を、PostgreSQL が実際にしまうのに使っているバイト数。圧縮されていれば、`octet_length` より小さくなります。 | 第20巻 UNIT 06 |
| `pg_relation_size('表')`・`pg_total_relation_size('表')` | 表の本体の大きさと、TOAST や索引も含めた全体の大きさ。 | 第20巻 UNIT 06 |
| `pg_size_pretty(バイト数)` | バイト数を、`136 kB` のような読みやすい形にします。 | 第20巻 UNIT 06 |
| `CREATE TEMP TABLE 表 AS SELECT …` | `SELECT` の結果から、一時的な表を作ります。つなぎを切ると、自動で消えます。 | 第20巻 UNIT 06 |
| `pg_attribute`・`attstorage` | 列の一覧と、その列のしまい方。`e` は EXTERNAL、`x` は EXTENDED（圧縮もする、ふつうの既定）です。 | 第20巻 UNIT 06 |
| `'表'::regclass` | 表の名前を、PostgreSQL の中の表の番号に変えます。`pg_attribute` で表を指定するときに使います。 | 第20巻 UNIT 06 |
| `SELECT … FOR UPDATE` | 読んだ行に鍵をかけます。同じ行に `FOR UPDATE` しようとするほかのトランザクションは、こちらが確定（または取り消し）するまで待ちます。 | 第20巻 UNIT 06 |
| `WITH 名前 AS ( … ) SELECT … FROM 名前` | `( … )` の中の結果に名前を付けて、後の `SELECT` で使います（CTE：共通テーブル式）。ここでは、`INSERT … RETURNING *` で足した行を、一覧と同じ列の形（`image_columns()`。日本時間の日時など）にして受け取るために使っています。 | 第20巻 UNIT 06 |
| `RETURNING *` | 足した行の、すべての列を返します。 | 第20巻 UNIT 06 |
| `pg_database_size('データベース')` | そのデータベース全体の大きさ（バイト数）。 | 第20巻 UNIT 08 |
| `sum(…)` | 列の値の合計。 | 第20巻 UNIT 08 |
| `coalesce(値, 0)` | 値が NULL（何も無い）なら 0 を使います。画像が1枚も無いとき、`sum` は NULL になるためです。 | 第22巻 UNIT 06 |

## コード: PostgreSQL の設定と仕組み {: #code-8 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| シグナル | 動いているプログラムに送る「合図」。`pg_ctl reload` は、サーバーに「設定ファイルを読み直して」という合図を送ります。合図を送るだけなので、すぐに戻ってきます。 | 第18巻 UNIT 07 |
| `search_path` | 表の名前だけを書いたとき（`notes` など）、どのスキーマから探すかの順番。テストでは、そのテストの箱だけにします。 | 第19巻 UNIT 07 |
| `default_toast_compression` | TOAST にしまうときに使う圧縮の方法の既定。この PostgreSQL では `lz4` でした。 | 第20巻 UNIT 06 |

## コード: Rust から DB を使う部品 {: #code-9 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `tokio_postgres::Config` | PostgreSQL へのつなぎの設定（ホスト・ポート・ロール・データベース・パスワードなど）。`"postgres://…".parse()` で URL から作れます。 | 第19巻 UNIT 04 |
| `.password(…)`・`.application_name(…)`・`.connect_timeout(…)` | 設定に、パスワード・つなぎの名前・つながるまで待つ時間を足します。 | 第19巻 UNIT 04 |
| `NoTls` | 通信を暗号化しない、という指定。同じコンピューターの中の PostgreSQL につなぐので、暗号化は要りません（第18巻 UNIT 07 の名簿で、自分自身からだけつなげるようにしています）。 | 第19巻 UNIT 04 |
| `Manager::from_config` | 「つなぎの作り方」を決めた物（マネージャー）を作ります。 | 第19巻 UNIT 04 |
| `RecyclingMethod::Fast` | 返ってきたつなぎを、次に貸す前に「切れていないか」だけを確かめる、という指定。 | 第19巻 UNIT 04 |
| `Pool::builder(…).max_size(…).wait_timeout(…).build()` | プールを作ります。`max_size` が作り置きの最大の数、`wait_timeout` が「全部貸し出し中のとき、何秒待つか」です。 | 第19巻 UNIT 04 |
| `Runtime::Tokio1` | 待ち時間を数えるのに tokio を使う、という指定。 | 第19巻 UNIT 04 |
| `pool.get().await` | プールから、つなぎを1本借ります。借りた物（`Client`）が片付く（変数のスコープが終わる）と、自動でプールに返ります。 | 第19巻 UNIT 04 |
| `simple_query("SELECT 1")` | 値を渡さない、簡単な SQL を送ります。`SELECT 1` は「1 を返して」というだけの SQL で、DB が答えられるかを確かめるのに使います。 | 第19巻 UNIT 04 |
| `client.transaction().await` | トランザクションを始めます（第7巻 UNIT 05）。返ってくる `Transaction` を `commit()` せずに片付けると、そのトランザクションの変更はすべて取り消されます（ROLLBACK）。 | 第19巻 UNIT 05 |
| `batch_execute(…)` | `;` で区切った、いくつもの SQL を続けて実行します。マイグレーションのファイルには `CREATE TABLE` と `CREATE INDEX` などが並んでいるので、これを使います。 | 第19巻 UNIT 05 |
| `&[&値1, &値2, …]` | `$1`・`$2` に入れる値を、順番に並べて渡します。どの値も `&` を付けて渡します。 | 第19巻 UNIT 06 |
| `query_one` | 行がちょうど1つ返ってくる SQL に使います。0 行や 2 行以上ならエラーです。 | 第19巻 UNIT 06 |
| `query_opt` | 行が 0 か 1 つ返ってくる SQL に使います。0 行なら `None` です。 | 第19巻 UNIT 06 |
| `query` | 何行でも返ってくる SQL に使います。結果は `Vec<Row>`（行の並び）です。 | 第19巻 UNIT 06 |
| `execute` | 行を返さない SQL（`DELETE` など）に使い、変わった行の数を返します。 | 第19巻 UNIT 06 |
| `row.try_get::<_, 型>(列の番号)` | 行の、その番号の列を、指定した Rust の型で読みます。型が合わなければ `Err` になります。番号は 0 から数えます。 | 第19巻 UNIT 06 |
| `config.connect(NoTls).await` | プールを通さずに、1本だけつなぎます。返ってくる2つのうち、`client` は SQL を送る物、`connection` は実際に通信をする係です。 | 第19巻 UNIT 07 |
| `tokio::spawn(connection)` | 通信をする係（`connection`）を、別の仕事として動かし続けます。これを忘れると、`client` で SQL を送っても、返事が来ずに止まったままになります。 | 第19巻 UNIT 07 |
| `config.options("-c 設定=値")` | つないだときに、そのつなぎだけで使う PostgreSQL の設定を決めます。 | 第19巻 UNIT 07 |
| `Identity::from_pkcs12(中身, パスワード)` | `.pfx`（PKCS#12）の中身を、パスワードで開いて、証明書と秘密の鍵の組にします。 | 第21巻 UNIT 07 |
| `TlsAcceptor::builder(…).min_protocol_version(…)` | HTTPS の受け付け役を作ります。`min_protocol_version` で、受け付ける TLS のいちばん古い版を決めます。 | 第21巻 UNIT 07 |

## コード: Rust {: #code-10 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `tokio-postgres` | Rust から PostgreSQL を使う部品。tokio の上で動き、`.await` で結果を待ちます。 | 第19巻 UNIT 02 |
| `deadpool-postgres` | tokio-postgres のつなぎを作り置きして貸し出す「プール」の部品。 | 第19巻 UNIT 02 |
| `split_once` | 文字列を、最初に見つかった区切りの所で2つに分けます。見つからなければ `None` です。 | 第19巻 UNIT 03 |
| <code>map_or(初めの値, &#124;…&#124; …)</code> | `Option` が `Some` なら中身を関数で変え、`None` なら初めの値を使います。 | 第19巻 UNIT 03 |
| `Duration::from_secs(5)` | 5 秒という長さの時間を表す値です。 | 第19巻 UNIT 04 |
| `std::time::SystemTime` | パソコンの時計で見た「ある瞬間」を表す型。`SystemTime::now()` で今の瞬間が取れます。 | 第19巻 UNIT 06 |
| `static NEXT: AtomicU32` | プログラム全体で1つだけある、いくつものスレッドから同時に増やしても数がずれない整数（atomic は「分けられない」という意味）。 | 第19巻 UNIT 07 |
| `fetch_add(1, Ordering::SeqCst)` | 今の値を返し、同時に 1 増やします。`Ordering::SeqCst` は「いちばん厳しい順番の守り方」の指定で、迷ったらこれを使います。 | 第19巻 UNIT 07 |
| `std::process::id()` | 今動いているプログラム（プロセス）の番号。テストの実行ファイルが違えば番号も違うので、名前が重なりません。 | 第19巻 UNIT 07 |
| <code>std::thread::spawn(move &#124;&#124; …).join()</code> | 新しいスレッドで仕事をさせ、`join()` でその終わりを待ちます。 | 第19巻 UNIT 07 |
| `tokio::runtime::Builder::new_current_thread().enable_all().build()` | 1つのスレッドだけで動く、小さな tokio のランタイムを作ります。`enable_all()` は、時間や通信の機能を全部使えるようにする指定です。 | 第19巻 UNIT 07 |
| `runtime.block_on(async { … })` | そのランタイムで `async` の処理を動かし、終わるまで待ちます。 | 第19巻 UNIT 07 |
| `std::io::Cursor::new(bytes)` | メモリの中のバイト列を、ファイルのように先頭から読めるようにする包み。image クレートはファイルのような物から読むので、受け取ったバイト列をこれで包んで渡します。 | 第20巻 UNIT 03 |
| <code>ImageFormat::Jpeg &#124; ImageFormat::Png &#124; …</code> | `match` の中の <code>&#124;</code> は「どれかに当てはまれば」という意味です。 | 第20巻 UNIT 03 |
| `0xEDB8_8320` | `0x` は 16 進数、`_` は読みやすくするための区切りで、数の値には関係ありません。 | 第20巻 UNIT 04 |
| `to_be_bytes()` | 数を、大きい桁が先に来る順（ビッグエンディアン）のバイトの並びにします。PNG の数は、この順で書く決まりです。 | 第20巻 UNIT 04 |
| `\x89`（`b"…"` の中） | バイトの並び（`b"…"`。第5巻）の中で、英数字で書けないバイトを、`\x` と 16 進数 2 桁で書く書き方。`\x89` は、16 進数で 89 のバイト1つです。`\r`（復帰）・`\n`（改行）も同じように、1 バイトを表します。 | 第20巻 UNIT 04 |
| `assert!(条件, "メッセージ {…:?}")` | 条件が成り立たないとき、メッセージを表示してテストを失敗にします。 | 第20巻 UNIT 04 |
| `let Some(…) = … else { … };` | 「`Some` なら中身を取り出して続ける。そうでなければ `else` の中を実行する（そこで必ず関数を抜ける）」という書き方（let-else）。 | 第20巻 UNIT 05 |
| `*const SecHandle`・`ptr::null()` | メモリの場所を、そのまま指す値（生ポインター）。C 言語の関数に「無し」を渡すときは、`ptr::null()`（どこも指さない）を使います。 | 第21巻 UNIT 03 |
| `// SAFETY:` のコメント | `unsafe` の前に、「なぜ安全と言えるか」を書いておく習慣。読む人が確かめやすくなります。 | 第21巻 UNIT 03 |
| UTF-16 | 1文字を 2 バイト（または 4 バイト）で表す決まり。Windows の関数の多くは、文字を UTF-16 で受け渡します。Rust の `String` は UTF-8 なので、読み替えが要ります。 | 第21巻 UNIT 03 |
| `unsafe impl Send for 型 {}`・`unsafe impl Sync for 型 {}` | 「この型は、スレッドをまたいで渡してよい（Send）・いくつものスレッドから同時に読んでよい（Sync）」と、書いた人が責任を持って宣言します。コンパイラーには確かめられないので `unsafe` です。 | 第21巻 UNIT 03 |
| `std::env::args().nth(2)` | コマンドに続けて書いた言葉の、3つ目（0 から数えて 2）を取り出します。`rustnote.exe selftest HTTP/名前` の `HTTP/名前` です。 | 第21巻 UNIT 04 |
| <code>error @ (A &#124; B &#124; C)</code> | 「A・B・C のどれかに当たったら、その値全体を `error` という名前で使う」という書き方。`@` の左が名前、右が形です。 | 第21巻 UNIT 05 |
| `.is_loopback()` | IP アドレスが、このパソコン自身を指す物（`127.0.0.1`・`::1`）かどうかを返します。 | 第21巻 UNIT 07 |
| `.transpose()` | `Option<Result<T, E>>` を `Result<Option<T>, E>` に入れ替えます。「証明書の設定があれば読み、読めなければエラー、設定が無ければ None」を、`?` 1つで書けます。 | 第21巻 UNIT 07 |
| `Command::new(…).arg(…).output()` | ほかのプログラムを動かし、終わるまで待って、終了コードと、画面に出した文（標準出力・標準エラー出力）を受け取ります。 | 第22巻 UNIT 04 |
| `io::pipe()` | パイプ（片方の口に書いた物が、もう片方の口から読める管）を作り、読む口と書く口を返します。 | 第22巻 UNIT 05 |
| `std::mem::forget(値)` | 値を、片付けずに手放します（`Drop` を呼ばない）。ここでは、パイプの書く口を閉じないために、わざと使います。 | 第22巻 UNIT 05 |
| `std::thread::Builder::new().name(…).spawn(…)` | 名前を付けて、新しいスレッドを作ります。 | 第22巻 UNIT 05 |
| `error.source()` | そのエラーの原因になった、1つ下のエラーを返します（無ければ `None`）。たどっていくと、いちばん元の原因まで行けます。 | 第22巻 UNIT 06 |
| `&(dyn std::error::Error + 'static)` | 「どんな種類のエラーでもよい」という受け取り方。`dyn` は、型を決めずに、トレイトで受け取る印です。 | 第22巻 UNIT 06 |
| `text.contains(&文字列)` | その文字列が、中に含まれているかを返します。 | 第22巻 UNIT 06 |

## コード: cargo {: #code-11 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `cargo run --example 名前` | `examples` フォルダの中の `名前.rs` を、ビルドして動かします。アプリ本体とは別の、試しや見本のためのプログラムを置く場所です。 | 第20巻 UNIT 02 |
| `cargo run … -- 引数` | `--` より後ろは、cargo ではなく、動かすプログラムに渡されます。 | 第20巻 UNIT 02 |
| `cargo build --target x86_64-pc-windows-msvc` | 今のパソコンとは別の種類のパソコン（ここでは x64 の Windows）向けに作ります。できた物は `target\x86_64-pc-windows-msvc\release\` に入ります。 | 第22巻 UNIT 02 |
| `env!("CARGO_BIN_EXE_rustnote")` | `tests\` のテストの中で、このプロジェクトの `rustnote.exe` の場所を表します。cargo が、テストの前に作っておいてくれます。 | 第22巻 UNIT 04 |

## コード: Topcoat・HTTP・HTML {: #code-12 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `enctype="multipart/form-data"` | フォームを、ファイルを送れる形（multipart：いくつかの部分に分けた形）で送ります。これが無いと、ファイルの中身は送られません。 | 第20巻 UNIT 05 |
| `<input type="file">` | ファイルを選ぶ欄。 | 第20巻 UNIT 05 |
| `accept="image/jpeg,…"` | ファイルを選ぶ画面で、最初に見せるファイルの種類。あくまで「見せ方」で、ほかのファイルも選べてしまうので、サーバーでも確かめます（UNIT 03）。 | 第20巻 UNIT 05 |
| `#[page(POST, with(BodyLimit::max(大きさ)))]` | このページだけ、受け取るリクエストの本文の上限を変えます。Topcoat の既定の上限は 2 MiB なので、画像を受け取るページだけ 11 MiB に上げています。 | 第20巻 UNIT 05 |
| `Multipart` | `multipart/form-data` のフォームを、欄（field）ごとに順番に読む物。`Cargo.toml` で `topcoat` に `features = ["multipart"]` を付けると使えます（第19巻 UNIT 02）。 | 第20巻 UNIT 05 |
| `multipart.next_field().await` | 次の欄を読みます。もう欄が無ければ `None` です。 | 第20巻 UNIT 05 |
| `field.name()`・`field.file_name()` | 欄の名前（`name="image"`）と、送られてきたファイルの名前。 | 第20巻 UNIT 05 |
| `field.bytes().await` | 欄の中身（ファイルの中身）を、全部読み取ります。 | 第20巻 UNIT 05 |
| `ContentTooLargeError` | 本文が `BodyLimit` の上限を超えたときに、Topcoat が返すエラーの型。 | 第20巻 UNIT 05 |
| `error.is::<型>()` | そのエラーの中身が、指定した型のエラーかどうかを調べます。 | 第20巻 UNIT 05 |
| `(ヘッダーの配列, Vec<u8>)` を返す | `#[route]` の関数が、ヘッダーの組と、本文のバイト列を返すと、Topcoat はそれを HTTP の返事にします。 | 第20巻 UNIT 07 |
| `HeaderValue::from_static("…")`・`HeaderValue::from_str(…)` | ヘッダーの値を作ります。`from_static` はプログラムに書いた決まった文字から、`from_str` は実行中にできた文字から作ります（使えない文字があれば `Err`）。 | 第20巻 UNIT 07 |
| `header::CACHE_CONTROL`・`header::X_CONTENT_TYPE_OPTIONS` | ヘッダーの名前の決まった書き方。 | 第20巻 UNIT 07 |
| `.ok_or_else(not_found)?` | `None` なら Topcoat の 404 のエラーにして、関数を抜けます。 | 第20巻 UNIT 07 |
| `Cache-Control: private, max-age=31536000, immutable` | `private` は「この人のブラウザだけが取っておいてよい（途中の共有の置き場所には置かない）」、`max-age=31536000` は「31,536,000 秒（365 日）は取っておいてよい」、`immutable` は「中身は変わらないので、期限内は確かめに来なくてよい」という意味です。 | 第20巻 UNIT 07 |
| `X-Content-Type-Options: nosniff` | ブラウザに「中身を見て形を推測せず、`Content-Type` のとおりに扱って」と伝えます。画像のふりをした別の物（HTML など）として扱われるのを防ぎます。 | 第20巻 UNIT 07 |
| `loading="lazy"` | 画像を、画面に見えそうな所まで来てから読みます。下の方の画像を、開いてすぐには読まないので、ページが早く表示されます。 | 第20巻 UNIT 07 |
| `href!(…, images::image_id: image.id)` | URL の中の値のうち、孫の階層のモジュール（`images::image_id`）で決めた値を、モジュールの道筋付きの名前で指定します。 | 第20巻 UNIT 07 |
| `WWW-Authenticate: Negotiate` | サーバーが 401 と一緒に返し、「Negotiate の方式で名乗ってください」と伝えます。後ろに値が付いているときは、NTLM の「問題」などの、続きのデータです。 | 第21巻 UNIT 02 |
| `Authorization: Negotiate 値` | ブラウザが、Windows に作ってもらった名乗りのデータを、base64 の文字にして送ります。 | 第21巻 UNIT 02 |
| `headers(cx)` | 届いたリクエストのヘッダーの一覧を返します。`.get(header::AUTHORIZATION)` で `Authorization` を取り出します。 | 第21巻 UNIT 05 |
| `remote_addr(cx)` | 接続の相手の IP アドレスとポート（`SocketAddr`）を返します。分からないときは `None` です。 | 第21巻 UNIT 05 |
| `response_headers(cx).append(名前, 値)` | これから返す返事に、ヘッダーを足します。`ask_negotiate` は、これで `WWW-Authenticate` を足します。 | 第21巻 UNIT 05 |
| `header::WWW_AUTHENTICATE`・`header::AUTHORIZATION` | ヘッダーの名前を、書き間違えないように定数にした物。 | 第21巻 UNIT 05 |
| `(StatusCode::UNAUTHORIZED)` | 画面と一緒に返す状態コードを、401 にします。 | 第21巻 UNIT 05 |
| `topcoat asset bundle --release --out フォルダ` | CSS などを、名前に指紋の付いた束にして、決めたフォルダに書き出します。`rustnote.exe` は、自分の隣の `assets\` から読みます。 | 第22巻 UNIT 02 |

## コード: 画像 {: #code-13 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `image/jpeg`・`image/png`・`image/gif`・`image/webp` | ブラウザやサーバーに、「中身はこの形の画像です」と伝える名前（MIME タイプ）。 | 第20巻 UNIT 02 |
| `dpi` | dots per inch。1インチ（2.54 cm）に並ぶ点の数。紙をスキャンするときの細かさで、300 dpi は書類のスキャンでよく使う細かさです。 | 第20巻 UNIT 02 |
| `ImageReader::new(…).with_guessed_format()` | 画像を読む係を作り、ファイルの先頭のバイト（形ごとに決まった印がある）を見て、何の形かを当てます。ファイル名の拡張子（`.jpg` など）は見ません。 | 第20巻 UNIT 03 |
| `reader.format()` | 当てた形。`Some(ImageFormat::Jpeg)` などで、分からなければ `None` です。 | 第20巻 UNIT 03 |
| `Limits` | 画像を読み取るときの上限（縦・横の最大、使ってよいメモリの最大）を決める物。 | 第20巻 UNIT 03 |
| `reader.into_decoder()` | 画像の中身を読み取る係（デコーダー）を取り出します。この時点では、縦横などの「頭の部分」だけを読んでいて、画素はまだ読んでいません。 | 第20巻 UNIT 03 |
| `decoder.orientation()` | 写真に記録された「向き」の情報（Exif）を読みます。 | 第20巻 UNIT 03 |
| `DynamicImage::from_decoder(decoder)` | 画素をすべて読み取り、メモリの中の画像（`DynamicImage`）にします。ここで初めて、画素の分のメモリを使います。 | 第20巻 UNIT 03 |
| `image.apply_orientation(…)` | 向きの情報に従って、画像を回したり裏返したりします。 | 第20巻 UNIT 03 |
| `image.width()`・`image.height()` | 画像の横と縦の画素の数。 | 第20巻 UNIT 03 |
| `image.resize(幅, 高さ, 縮め方)` | 縦横の比を保ったまま、決めた幅と高さの枠に収まるように縮めます。`resize(1600, 1600, …)` なら、長い辺が 1600 になります。 | 第20巻 UNIT 03 |
| `FilterType::CatmullRom` | 縮めるときに、まわりの画素の色をどう混ぜるかの方法の1つ。きれいさと速さの釣り合いがよい方法です。 | 第20巻 UNIT 03 |
| `webp::WebPConfig::new()` | WebP を作るときの設定。`quality`（画質 0〜100）と `method`（0〜6。大きいほど時間をかけて小さくする）を決めます。 | 第20巻 UNIT 03 |
| `image.color().has_alpha()` | その画像が、透明さ（アルファ）の情報を持っているか。 | 第20巻 UNIT 03 |
| `to_rgba8()`・`to_rgb8()` | 画素を、「赤・緑・青・透明さ」の4つ（RGBA）か、「赤・緑・青」の3つ（RGB）の、それぞれ 8 ビットの並びにします。 | 第20巻 UNIT 03 |
| `webp::Encoder::from_rgb(…).encode_advanced(&config)` | 画素の並びを、設定に従って WebP のファイルのバイト列にします。 | 第20巻 UNIT 03 |
| `memory.to_vec()` | できた WebP を、Rust の `Vec<u8>`（バイトの並び）に写します。 | 第20巻 UNIT 03 |
| `decoder.total_bytes()` | その画像を読み取ったときに要るバイト数（縦 × 横 × 1画素のバイト数）。画素を読む前に、頭の部分だけから計算できます。 | 第20巻 UNIT 04 |
| PNG のチャンク（`IHDR`・`IDAT`・`IEND`） | PNG のファイルは、最初の 8 バイトの印（`\x89PNG\r\n\x1a\n`）の後に、「チャンク」という部分が並んだ物です。`IHDR` は縦横や色の種類、`IDAT` は画素のデータ（zlib で圧縮した物）、`IEND` はおしまいの印です。 | 第20巻 UNIT 04 |
| CRC-32 | データが壊れていないかを確かめるための、32 ビットの数。PNG は、チャンクごとに付けます。 | 第20巻 UNIT 04 |

## コード: curl {: #code-14 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `curl.exe -w "…%{http_code}"` | 返事の後に、決めた書式で情報を表示します。`%{http_code}` は状態コード（200 など）です。 | 第19巻 UNIT 08 |
| `curl -D -` | 返事のヘッダーを、画面（`-` は画面の意味）に表示します。 | 第20巻 UNIT 07 |
| `curl --negotiate -u :` | Negotiate の方式で名乗ります。`-u :` は「ユーザー名とパスワードは空。今ログインしているアカウントを使う」という意味です。 | 第21巻 UNIT 02 |
| `curl -k` | 証明書が信じられなくても、つなぎます（確かめを飛ばす）。本物のサーバーには使いません。 | 第21巻 UNIT 07 |
| `curl.exe -o NUL` | 返事の中身を捨てます（`NUL` は Windows の「どこにも書かない」場所）。 | 第22巻 UNIT 06 |
| `curl.exe --max-time 10` | 10 秒で返事が終わらなければ、あきらめます。 | 第22巻 UNIT 06 |
| `%{time_total}` | 全部にかかった秒数。 | 第22巻 UNIT 06 |

## コード: RustNote の設定 {: #code-15 }

| コード | 意味と使い方 | 初めて出てくる所 |
|---|---|---|
| `postgres://ロール@ホスト:ポート/データベース` | PostgreSQL の場所を1行で書く形。第18巻 UNIT 05 の4つの情報（`-U`・`-h`・`-p`・`-d`）を、1つにまとめた物です。 | 第19巻 UNIT 03 |
| `DATABASE_PASSWORD` | PostgreSQL のパスワード。`DATABASE_URL` とは別に書きます。 | 第19巻 UNIT 03 |
| `TEST_DATABASE_URL`・`TEST_DATABASE_PASSWORD` | 自動テスト（`cargo test`）が使う PostgreSQL。本物の `rustnote` とは別のデータベース（`rustnote_test`）にします。 | 第19巻 UNIT 03 |
| `'…'`（.env の値） | `.env` で、値を `'` で囲むと、中の文字（`\` など）を、そのままの文字として読みます。 | 第19巻 UNIT 03 |
| `MAX_IMAGES_PER_NOTE` | 1 つのノートに付けられる画像の数の上限（10）。`src\domain.rs` にあります。 | 第20巻 UNIT 06 |

## 言葉: サーバーと Windows {: #word-1 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| 仮想サーバー | 大きなコンピューターの中に、ソフトウェアで作った、1台のコンピューターのような物 | 第17巻 UNIT 01 |
| Windows Server | サーバー用の Windows | 第17巻 UNIT 01 |
| LTSC | 長く（何年も）直しの版が出る、Windows Server の出し方 | 第17巻 使うツールと版 |
| デスクトップ エクスペリエンス | Windows Server の、画面のある入れ方 | 第17巻 UNIT 03 |
| x64・ARM64 | CPU の種類。会社のサーバーの多くは x64 | 第17巻 UNIT 03 |
| リモートデスクトップ | ネットワークの先のコンピューターの画面を見て、操作する仕組み（3389 番） | 第17巻 UNIT 03 |
| Windows サービス | ログインしていなくても、Windows が起動すると自動で動くプログラム | 第18巻 UNIT 04 |
| SCM | サービス コントロール マネージャー。サービスの起動・停止を指示する Windows の仕組み | 第22巻 UNIT 04 |
| NETWORK SERVICE | Windows に初めからある、サービス用のアカウント。パスワードが無い | 第22巻 UNIT 01 |
| タスク スケジューラ | 決まった時刻にプログラムを動かす Windows の機能 | 第18巻 UNIT 09 |
| イベント ログ | Windows が、起きたことを記録する場所。「Application」はアプリ用 | 第22巻 UNIT 04 |
| NTFS・exFAT | ドライブの形。NTFS は許可を持てる。exFAT は持てない | 第17巻 UNIT 06 |
| 継承（inheritance） | 親のフォルダの許可を、中のファイルやフォルダが引き継ぐこと | 第22巻 UNIT 03 |
| 環境変数 | プログラムに、外から設定を渡すための「名前と値」の組。`PATH` など | 第18巻 UNIT 02 |
| PATH | コマンドの名前だけで実行できるように、プログラムを探すフォルダを並べた環境変数 | 第18巻 UNIT 02 |
| タイムゾーン | 時刻の地域。日本は UTC+09:00 | 第17巻 UNIT 06 |
| ワーキング セット | プログラムが、今、実際のメモリに載せている分 | 第17巻 UNIT 02 |
| 共有メモリ | いくつかのプログラムが、一緒に使うメモリ | 第17巻 UNIT 02 |
| パイプ | 片方の口に書いた物が、もう片方の口から読める管 | 第22巻 UNIT 05 |
| CP932・UTF-8 | 日本語の文字をバイトにする決まり。Windows の古い決まりが CP932 | 第18巻 UNIT 08 |
| UTF-16 | 1文字を 2 バイト（または 4 バイト）で表す決まり。Windows の関数が使う | 第21巻 UNIT 03 |
| zip | いくつかのファイルを、1つにまとめて小さくした物 | 第17巻 UNIT 05 |
| 指紋（SHA-256） | ファイルの中身から計算した、決まった長さの文字。1バイト違っても変わる | 第17巻 UNIT 05 |

## 言葉: ネットワーク {: #word-2 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| DNS | 名前を、コンピューターの番号（IP アドレス）に直す仕組み | 第17巻 UNIT 03 |
| 固定の IP アドレス | 変わらない、コンピューターの番号 | 第17巻 UNIT 03 |
| IP アドレス | ネットワークの中でコンピューターを見分ける番号。`127.0.0.1`・`::1` は自分自身 | 第18巻 UNIT 07 |
| ポート | 1台のコンピューターの中の「窓口の番号」。PostgreSQL の既定は 5432 | 第18巻 UNIT 01 |
| 0.0.0.0 | 「このサーバーの、どの入口からでも受け付ける」という意味のアドレス | 第22巻 UNIT 01 |
| ファイアウォール | 外からの接続を、通すか止めるかを決める仕組み | 第22巻 UNIT 04 |
| ローカル イントラネット | Windows が「社内のサイト」として扱うサイトの区分 | 第21巻 UNIT 08 |
| リバース プロキシ・ロード バランサー | サーバーの前に立って、要求を取り次ぐ・振り分けるサーバー | 第21巻 UNIT 08 |

## 言葉: 会社のアカウントとログイン {: #word-3 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| ドメイン・ドメインコントローラー | 会社のアカウントのまとまりと、それを管理するコンピューター | 第17巻 UNIT 01 |
| ドメイン・Active Directory | 会社の中のパソコンとアカウントを、まとめて管理する仕組み | 第21巻 UNIT 01 |
| 統合 Windows 認証 | Windows にログインしている人を、そのままアプリの利用者として受け入れる仕組み | 第21巻 UNIT 01 |
| Kerberos | ケルベロス。ドメインの中で使う、チケットで確かめる方式。1往復 | 第21巻 UNIT 01 |
| NTLM | エヌティーエルエム。古くからある、問題と答えで確かめる方式。2往復 | 第21巻 UNIT 01 |
| Negotiate | Kerberos が使えれば Kerberos、使えなければ NTLM、と決める方式 | 第21巻 UNIT 01 |
| SSPI | Windows の、認証を呼び出す窓口（関数の集まり） | 第21巻 UNIT 01 |
| HRESULT | Windows の関数が返す、成功・失敗と理由の番号。失敗は 0x8 で始まる | 第21巻 UNIT 03 |
| SPN | サーバーの名前（`HTTP/名前`）。Kerberos が、チケットを作る相手を探すのに使う | 第21巻 UNIT 04 |
| SID | Windows が、アカウントやグループに付ける番号 | 第21巻 UNIT 06 |
| 通行証（アクセストークン） | ログインした人が、どのグループに入っているかの一覧 | 第21巻 UNIT 06 |
| グループ ポリシー | 会社のパソコンの設定を、まとめて配る仕組み | 第21巻 UNIT 08 |

## 言葉: 証明書と HTTPS {: #word-4 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| 自己署名の証明書 | 誰の印も押していない、自分で作った証明書。練習用 | 第21巻 UNIT 07 |
| 認証局 | 証明書を発行し、「本物だ」と保証する仕組み。会社の中にもある | 第21巻 UNIT 07 |
| .pfx（PKCS#12） | 証明書と秘密の鍵を、パスワードで包んだファイル | 第21巻 UNIT 07 |
| 証明書の期限 | 証明書が使える最後の日。過ぎるとブラウザが警告を出す | 第22巻 UNIT 08 |

## 言葉: PostgreSQL {: #word-5 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| DB サーバー | データベースを預かり、ほかのプログラムからの注文（SQL）を受け付ける、ずっと動いているプログラム | 第18巻 UNIT 01 |
| PostgreSQL | ポストグレス・キュー・エル。無料で使える DB サーバー。この巻では 19 を使う | 第18巻 UNIT 01 |
| マイナー版・メジャー版 | 19.0 → 19.1（直しだけ）と、19 → 20（形が変わる）の違い | 第18巻 UNIT 01 |
| データの置き場所（クラスタ） | `initdb` で作る、PostgreSQL のデータを全部入れるフォルダ | 第18巻 UNIT 03 |
| ロケール | 言語や国による決まり（文字の並べ順など）。この巻では builtin の C.UTF-8 | 第18巻 UNIT 03 |
| scram-sha-256 | パスワードを、そのまま送らずに確かめる方法 | 第18巻 UNIT 03 |
| psql | PostgreSQL に文字でつないで、SQL を打つ道具 | 第18巻 UNIT 05 |
| ロール | PostgreSQL の利用者（とグループ） | 第18巻 UNIT 03 |
| 最小の権限 | 仕事に要る権限だけを与える考え方 | 第18巻 UNIT 06 |
| pg_hba.conf | つないで来た人を通すかを決める名簿のファイル | 第18巻 UNIT 07 |
| 統計情報 | 表の中身の傾向。PostgreSQL が速い読み方を選ぶのに使う | 第18巻 UNIT 10 |
| スキーマ | 1つのデータベースの中の、表を入れる箱。普段の表は `public` の箱に入っている | 第19巻 UNIT 07 |
| トランザクション | いくつかの変更を「全部するか、全部しないか」にまとめる仕組み | 第19巻 UNIT 05 |
| アドバイザリロック | 番号で決める、アプリどうしの約束の鍵。表やデータには何もしない | 第19巻 UNIT 05 |
| upsert | 「無ければ追加、あれば更新」を1回で行うこと（update と insert を合わせた言葉） | 第19巻 UNIT 06 |
| マイグレーション | 表を作ったり変えたりする SQL を、番号の順に1回ずつ流す仕組み | 第19巻 UNIT 05 |
| UTC | 世界の基準の時刻。日本の時刻は UTC より 9 時間進んでいる（`+09`） | 第19巻 UNIT 05 |
| idle in transaction | トランザクションの途中のまま、何もしていないつなぎの状態。長く続くと、ほかの処理を待たせる | 第19巻 UNIT 07 |
| BYTEA | PostgreSQL の、バイトの並びをしまう型 | 第20巻 UNIT 06 |
| TOAST | PostgreSQL が、大きな値を表の本体とは別の所にしまう仕組み | 第20巻 UNIT 06 |
| VACUUM・autovacuum | PostgreSQL の掃除。消した行の跡を片付けて使い回せるようにする | 第20巻 UNIT 08 |

## 言葉: Rust とアプリの部品 {: #word-6 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| クレート | Rust の部品（ライブラリ）。`Cargo.toml` の `[dependencies]` に書いて使う | 第19巻 UNIT 02 |
| リポジトリ | データのしまい方・取り出し方を引き受ける部品。ページの処理は、この部品の約束（trait）だけを知っている | 第19巻 UNIT 01 |
| tokio-postgres | Rust から PostgreSQL に SQL を送る部品 | 第19巻 UNIT 02 |
| deadpool-postgres | tokio-postgres のつなぎを作り置きして貸し出す部品 | 第19巻 UNIT 02 |
| プール | つなぎを作り置きして、借りて、返す仕組み | 第19巻 UNIT 04 |
| タイムアウト | 決めた時間を過ぎたら、待つのをやめること | 第19巻 UNIT 04 |
| 秘密の値（Secret） | パスワードなど、ログや画面に出してはいけない値。`Secret` 型に包んで、表示されないようにする | 第19巻 UNIT 03 |
| multipart | フォームを、いくつかの部分に分けて送る形。ファイルを送るときに使う | 第20巻 UNIT 05 |
| キャッシュ | 一度取ってきた物を、手元に取っておいて使い回すこと | 第20巻 UNIT 07 |
| ヘルスチェック | アプリが動いているか、DB と話せるかを、外から確かめること（RustNote では `GET /health`） | 第19巻 UNIT 08 |

## 言葉: 画像 {: #word-7 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| 画素・ピクセル | 画像を作っている、いちばん小さな色の点 | 第20巻 UNIT 02 |
| 非可逆圧縮・可逆圧縮 | 情報を捨てて小さくする（元に戻らない）縮め方と、何も捨てない縮め方 | 第20巻 UNIT 02 |
| 画質（quality） | 非可逆圧縮で、どのくらい捨てるかの目盛り。0〜100 | 第20巻 UNIT 02 |
| WebP | ウェッピー。Google が作った画像の形。JPEG より小さくなりやすい | 第20巻 UNIT 02 |
| サムネイル | 一覧で見せるための、小さく縮めた画像 | 第20巻 UNIT 02 |
| MiB | メビバイト。1024 × 1024 バイト | 第20巻 UNIT 02 |
| dpi | 1 インチに並ぶ点の数。スキャンの細かさ | 第20巻 UNIT 02 |
| デコード・エンコード | 画像のファイルを画素の並びに戻すこと・画素の並びをファイルにすること | 第20巻 UNIT 03 |
| Exif | 写真に、撮った日時・向き・場所などを書き込む決まり | 第20巻 UNIT 03 |
| RGB・RGBA | 色を赤・緑・青（と透明さ）の明るさで表す方法 | 第20巻 UNIT 03 |
| 画像の爆弾 | ファイルは小さいのに、読み取ると巨大になる画像 | 第20巻 UNIT 04 |

## 言葉: 運用 {: #word-8 }

| 言葉 | 意味 | 初めて出てくる所 |
|---|---|---|
| ログ | プログラムが何をしたかの記録 | 第18巻 UNIT 08 |
| ログのローテーション | ログのファイルが大きくなったら、名前を変えて新しいファイルにすること | 第22巻 UNIT 05 |
| バックアップ・リストア | 写しを取ること・写しから戻すこと | 第18巻 UNIT 09 |
| 戻す訓練 | バックアップを実際に戻して、使えるかを確かめる練習 | 第22巻 UNIT 07 |
| CSV | 値を `,` で区切って並べた、表計算ソフトで開ける文字のファイル | 第22巻 UNIT 06 |

## この巻のまとめ

- Windows 版で初めて出てきたコードと言葉を、内容ごとに並べました。分からない物があったら、「初めて出てくる所」へ戻ります。
- 第0巻〜第14巻の分は付録 2（第15巻）に、やりたいことから探すときは付録 3（第16巻）にあります。
