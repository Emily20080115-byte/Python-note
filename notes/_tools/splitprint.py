# 把 md 拆成：手抄版（程式換成編號提示）＋ 程式碼列印版
import re, sys
src, hand_out, code_out, chap = sys.argv[1:5]
import os
skip_ids = set()
if len(sys.argv) > 5 and os.path.exists(sys.argv[5]):
    skip_ids = {x.strip() for x in open(sys.argv[5]) if x.strip()}
L = open(src).read().split('\n')
def sp(l):
    m = re.match(r'^(>\s?)', l); return (m.group(1) if m else ''), (l[len(m.group(1)):] if m else l)
CELL = re.compile(r'^```(python|output|result|error)\s*$')
hand = []; code = []
h1 = h2 = h3 = ''; lasttitle = ''; k = 0; i = 0
emitted_sec = None
def fence_end(j):
    j += 1
    while sp(L[j])[1].rstrip() != '```': j += 1
    return j
while i < len(L):
    pfx, t = sp(L[i])
    if t.startswith('# '): h1 = t[2:]; code.append('# ' + h1 + '（程式碼列印版）'); code.append('')
    elif t.startswith('## '): h2 = t[3:]; h3 = ''; lasttitle = ''
    elif t.startswith('### '): h3 = t[4:]; lasttitle = ''
    m = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', t)
    if pfx and m: lasttitle = (m.group(1) + ('　' + m.group(2) if m.group(2) else '')).strip()
    # 資料檔 + text fence 緊接在程式前 → 一起搬
    datafile = None
    if t.startswith('資料檔 `'):
        j = i + 1
        while j < len(L) and sp(L[j])[1].strip() == '': j += 1
        if j < len(L) and sp(L[j])[1].strip() == '```text':
            e = fence_end(j); n2 = e + 1
            while n2 < len(L) and sp(L[n2])[1].strip() == '': n2 += 1
            if n2 < len(L) and sp(L[n2])[1].strip() == '```python':
                datafile = (i, e, n2)
    if CELL.match(t) or datafile:
        start = i; grp = []
        if datafile:
            grp += [sp(x)[1] for x in L[datafile[0]:datafile[1]+1]] + ['']
            i = datafile[2]
        # 收集連續的 cell fence（中間只能有空行）
        while i < len(L):
            p2, t2 = sp(L[i])
            if CELL.match(t2):
                e = fence_end(i)
                grp += [sp(x)[1] for x in L[i:e+1]] + ['']
                i = e + 1
            elif t2.strip() == '':
                i += 1
            else: break
        k += 1
        label = f'程式 {chap}-{k}'
        if f'{chap}-{k}' in skip_ids:
            # 刪掉：手抄版也拿掉緊接在前面的「✏️／💻」題目標題
            j = len(hand) - 1
            while j >= 0 and sp(hand[j])[1].strip() == '': j -= 1
            if j >= 0 and re.match(r'^>\s?\*\*(✏️|💻)', hand[j]):
                del hand[j:]
            continue
        sec = h3 or h2
        if sec != emitted_sec:
            code.append(f'## {h2}' + (f'　›　{h3}' if h3 else '')); code.append(''); emitted_sec = sec
        code.append(f'<div class="plabel">{label}　<span>{lasttitle}</span></div>'); code.append('')
        code += grp
        hand.append(pfx + f'<div class="pref">🖨 <b>{label}</b>　程式碼和執行結果在「程式碼列印版」，印出來貼在這裡</div>')
        hand.append(pfx.rstrip())
        continue
    hand.append(L[i]); i += 1
open(hand_out, 'w').write('\n'.join(hand))
open(code_out, 'w').write('\n'.join(code))
print(src, k)
