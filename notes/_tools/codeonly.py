# 從 .code.md 做出「只有程式碼」版：拿掉標題、題目名稱、資料檔說明，只留小編號＋程式＋結果
import re, sys
L = open(sys.argv[1]).read().split('\n'); out = []; i = 0
while i < len(L):
    l = L[i]
    if l.startswith('#'): i += 1; continue
    if l.startswith('資料檔 `'):
        i += 1
        while L[i].strip() != '```text': i += 1
        i += 1
        while L[i].strip() != '```': i += 1
        i += 1; continue
    m = re.match(r'<div class="plabel">程式 (\S+)', l)
    if m: out.append(f'<div class="nlabel">{m.group(1)}</div>'); i += 1; continue
    out.append(l); i += 1
open(sys.argv[2], 'w').write('\n'.join(out))
