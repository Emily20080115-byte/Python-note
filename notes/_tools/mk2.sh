#!/bin/bash
# usage: mk2.sh <basename> <chap label>  → 手抄版 PDF（notes/<basename>.pdf）＋ 程式碼版（/tmp/build/<basename>.code.pdf）
set -e
N=/mnt/project-files/notes
python3 /tmp/nb/splitprint.py "$N/$1.md" "/tmp/build/$1.hand.md" "/tmp/build/$1.code.md" "$2" "$N/_tools/純程式碼_刪除編號.txt" >/dev/null
cd /tmp/build
python3 /tmp/nb/condense.py "$1.hand.md" "$1.hand.md"
[ -f "$N/_hand/$1.md" ] && cp "$N/_hand/$1.md" "$1.hand.md"   # 手動精簡版優先
for v in hand code; do
  python3 /tmp/nb/nbrender.py "$1.$v.md" "$1.$v.nb.md"
  pandoc "$1.$v.nb.md" -f markdown-native_divs-markdown_in_html_blocks -s --no-highlight --metadata title=" " -c /tmp/build/style.css $( [ $v = hand ] && echo "-c /tmp/build/hand.css" ) --embed-resources -o "/tmp/build/$1.$v.html"
done
node pdf.js "/tmp/build/$1.hand.html" "$N/$1.pdf"
node pdf.js "/tmp/build/$1.code.html" "/tmp/build/$1.code.pdf"
echo "$1 hand $(pdfinfo $N/$1.pdf | grep Pages | awk '{print $2}') code $(pdfinfo /tmp/build/$1.code.pdf | grep Pages | awk '{print $2}')"
