# md（含 python/output/result/error/syntax 區塊）→ 給 pandoc 的 md（Jupyter 樣式 raw HTML）
import re, sys, html
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter
src, dst = sys.argv[1], sys.argv[2]
L = open(src).read().split('\n')
def sp(l):
    m = re.match(r'^(>\s?)', l); return (m.group(1) if m else ''), (l[len(m.group(1)):] if m else l)
def nl(s): return s.replace('\n', '&#10;')
fmt = HtmlFormatter(nowrap=True)
n = 0
out = []; i = 0
cur = None  # open cell list of html parts
def close():
    global cur
    if cur:
        out.append(cur[0] + '<div class="cell">' + ''.join(cur[1:]) + '</div>')
        out.append(cur[0].rstrip())
    cur = None
while i < len(L):
    pfx, t = sp(L[i])
    m = re.match(r'^```(python|output|result|error|syntax)\s*$', t)
    if m:
        kind = m.group(1)
        j = i + 1
        while sp(L[j])[1].rstrip() != '```': j += 1
        body = '\n'.join(sp(x)[1] for x in L[i+1:j])
        if kind == 'python':
            close(); n += 1
            code = highlight(body, PythonLexer(), fmt).rstrip('\n')
            cur = [pfx, f'<div class="inp"><div class="pr">[{n}]:</div><pre class="src hl">{nl(code)}</pre></div>']
        elif kind == 'syntax':
            close()
            out.append(pfx + f'<div class="syn"><span class="lab">語法格式（不能直接執行）</span><pre>{nl(html.escape(body))}</pre></div>')
            out.append(pfx.rstrip())
        else:
            if cur is None: raise SystemExit(f'{src}:{i+1} output without cell')
            if kind == 'result':
                cur.append(f'<div class="outp"><div class="pr o">[{n}]:</div><pre>{nl(html.escape(body))}</pre></div>')
            elif kind == 'error':
                cur.append(f'<div class="outp"><div class="pr"></div><pre class="err">{nl(html.escape(body.replace("In[@]", f"In[{n}]")))}</pre></div>')
            else:
                if body.strip():
                    cur.append(f'<div class="outp"><div class="pr"></div><pre>{nl(html.escape(body))}</pre></div>')
        i = j + 1
        continue
    if t.strip() == '' : 
        out.append(L[i]); i += 1; continue
    close()
    out.append(L[i]); i += 1
close()
open(dst, 'w').write('\n'.join(out))
