#!/bin/bash
# usage: mk.sh <md basename without .md>
cd /mnt/project-files/notes && python3 /tmp/nb/nbrender.py "$1.md" "/tmp/build/$1.nb.md" && cp -r img /tmp/build/ 2>/dev/null; cd /tmp/build && pandoc "$1.nb.md" -f markdown-native_divs-markdown_in_html_blocks -s --no-highlight --metadata title=" " -c /tmp/build/style.css --embed-resources -o "/tmp/build/$1.html" && node /tmp/build/pdf.js "/tmp/build/$1.html" "/mnt/project-files/notes/$1.pdf" && pdfinfo "/mnt/project-files/notes/$1.pdf" | grep Pages
