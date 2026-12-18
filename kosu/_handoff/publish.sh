#!/bin/bash
# 使い方: bash publish.sh <ファイルの一覧.txt> <題（docs(kosu): …）> [本文のファイル]
# 一覧のファイルを main の写し（MAINWT）に写して main に送り、同じ物を wip に記録して送る。
# 一覧の行が「rm <ファイル>」の時は、そのファイルを main と wip の両方から消す。
set -e
LIST="$1"; TITLE="$2"; BODY="${3:-}"
DEF=C:/Users/oltot/Documents/git-projects/def
MAINWT=C:/Users/oltot/AppData/Local/Temp/claude/s/006613645567/scratchpad/main-wt
WIP=wip/enrich-materials-2026-10-15
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
cd "$DEF"
# 秘密の文字が無いか（check.py の道具と同じ考え。指紋で探す物は check.py で）
while IFS= read -r f; do
  [ -z "$f" ] && continue
  case "$f" in "rm "*) continue;; esac
  if [ ! -e "$f" ]; then echo "無い: $f"; exit 1; fi
  if grep -a -q -i "azurewebsites\.net\|PUBLISHPROFILE_[0-9A-F]\{6,\}" "$f" && [ "$f" != "kosu/_tools/check.py" ]; then echo "秘密の文字: $f"; exit 1; fi
done < "$LIST"
git -C "$MAINWT" pull -q --ff-only origin main
while IFS= read -r f; do [ -z "$f" ] && continue; case "$f" in "rm "*) continue;; esac; mkdir -p "$MAINWT/$(dirname "$f")"; cp "$f" "$MAINWT/$f"; done < "$LIST"
cd "$MAINWT"
while IFS= read -r f; do [ -z "$f" ] && continue; case "$f" in "rm "*) git rm -q --ignore-unmatch -- "${f#rm }";; *) git add -- "$f";; esac; done < "$LIST"
if [ -n "$BODY" ]; then MSG="$TITLE"$'\n\n'"$(cat "$BODY")"$'\n\n'"$TRAILER"; else MSG="$TITLE"$'\n\n'"$TRAILER"; fi
git commit -q -m "$MSG"
git push -q origin main
echo "main: $(git log --oneline -1)"
cd "$DEF"
while IFS= read -r f; do [ -z "$f" ] && continue; case "$f" in "rm "*) git rm -q --ignore-unmatch -- "${f#rm }";; *) git add -- "$f";; esac; done < "$LIST"
git commit -q -m "wip: $TITLE（mainと同じ内容）"$'\n\n'"$TRAILER"
git push -q origin "$WIP"
echo "wip:  $(git log --oneline -1)"
git fetch -q origin
if [ -z "$(git diff --stat origin/main HEAD -- kosu)" ]; then echo "kosu は main と wip で同じ"; else echo "注意: kosu が main と wip で違う"; git diff --stat origin/main HEAD -- kosu | tail -3; fi
