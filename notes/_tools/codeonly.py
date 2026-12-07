# 從 .code.md 做出「只有程式碼」版：拿掉標題、題目名稱、資料檔說明，只留小編號＋程式＋結果
# 第 3 個參數（可省略）：要刪掉的編號檔（一行一個，例如 2-6）
import re, sys, os
L = open(sys.argv[1]).read().split('\n'); out = []; i = 0
skip_ids = set()
if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
    skip_ids = {x.strip() for x in open(sys.argv[3]) if x.strip()}
skipping = False
while i < len(L):
    l = L[i]
    m = re.match(r'<div class="plabel">程式 (\S+)', l)
    if m:
        skipping = m.group(1) in skip_ids
        if not skipping: out.append(f'<div class="nlabel">{m.group(1)}</div>')
        i += 1; continue
    if l.startswith('#'): i += 1; continue
    if skipping: i += 1; continue
    if l.startswith('資料檔 `'):
        i += 1
        while L[i].strip() != '```text': i += 1
        i += 1
        while L[i].strip() != '```': i += 1
        i += 1; continue
    out.append(l); i += 1
open(sys.argv[2], 'w').write('\n'.join(out))
