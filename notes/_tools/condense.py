# 手抄版精簡：例題標題和程式編號合成一行、拿掉 ★ 自己補充的條目、拿掉重複的圖說
import re, sys
L = open(sys.argv[1]).read().split('\n')
out = []
PREF = re.compile(r'^(>\s?)?<div class="pref">🖨 <b>(程式 [^<]+)</b>.*</div>$')
def pref(label, title=''):
    t = f'　{title}' if title else ''
    return f'<div class="pref">🖨 <b>{label}</b>{t}</div>'
i = 0
while i < len(L):
    l = L[i]
    # 圖說（pandoc 已用 alt 文字當圖說，這行重複）
    if re.match(r'^\*圖：.*\*$', l.strip()): i += 1; continue
    # ★ 條目（連同底下縮排的子項目）
    m = re.match(r'^(>\s?)?(\s*)- ★', l)
    if m:
        ind = len(m.group(2)); i += 1
        while i < len(L):
            m2 = re.match(r'^(>\s?)?(\s*)\S', L[i])
            if m2 and len(m2.group(2)) > ind and not re.match(r'^(>\s?)?\s*$', L[i]): i += 1
            else: break
        continue
    # 「> **✏️ 小例題**　xxx」或「### 練習 n　xxx」後面接程式編號 → 合成一行
    mt = re.match(r'^>\s?\*\*((?:✏️|💻)[^*]*)\*\*\s*(.*)$', l)
    mh = re.match(r'^### (練習 .*)$', l)
    if mt or mh:
        j = i + 1
        while j < len(L) and L[j].strip() in ('', '>'): j += 1
        if j < len(L) and PREF.match(L[j]):
            label = PREF.match(L[j]).group(2)
            title = (mt.group(1).strip() + '　' + mt.group(2).strip()) if mt else mh.group(1)
            out.append(pref(label, title.strip('　'))); out.append('')
            i = j + 1; continue
    mp = PREF.match(l)
    if mp:
        out.append((mp.group(1) or '') + pref(mp.group(2))); i += 1; continue
    out.append(l); i += 1
open(sys.argv[2], 'w').write('\n'.join(out))
