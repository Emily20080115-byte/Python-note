#!/bin/bash
# usage: mkv.sh <basename> <chap> <刪除編號檔> <輸出資料夾>：產生手抄版、列印版、純程式碼版到輸出資料夾（不覆蓋 notes/ 裡的舊檔）
set -e
N=/mnt/project-files/notes; O="$4"; mkdir -p "$O"
cd /tmp/build
python3 /tmp/nb/splitprint.py "$N/$1.md" "$O/$1.hand.md" "$O/$1.code.md" "$2" "$3" >/dev/null
python3 /tmp/nb/condense.py "$O/$1.hand.md" "$O/$1.hand.md"
python3 /tmp/nb/codeonly.py "$O/$1.code.md" "$O/$1.only.md" "$3"
for v in hand code only; do
  python3 /tmp/nb/nbrender.py "$O/$1.$v.md" "$1.$v.nb.md"
  pandoc "$1.$v.nb.md" -f markdown-native_divs-markdown_in_html_blocks -s --no-highlight --metadata title=" " -c /tmp/build/style.css $( [ $v = hand ] && echo "-c /tmp/build/hand.css" ) --embed-resources -o "/tmp/build/$1.$v.html"
  node pdf.js "/tmp/build/$1.$v.html" "$O/$1.$v.pdf"
done
