# Jupyter 模擬執行器：從 stdin 讀 JSON blocks，每個 block 拆成 cells，回傳 JSON
import sys, ast, io, json, os, traceback, builtins
blocks = json.load(sys.stdin)
NS = {'__name__': '__main__'}
_real_print = builtins.print
res = []
class Feed:
    def __init__(s, items): s.items = list(items)
def do_block(b):
    for name, content in (b.get('files') or {}).items():
        open(name, 'w').write(content)
    inputs = list(b.get('inputs') or [])
    buf = io.StringIO()
    def fake_input(p=''):
        v = inputs.pop(0) if inputs else ''
        p = str(p)
        buf.write(p + ('' if (not p or p.endswith(' ')) else ' ') + v + '\n')
        return v
    NS['input'] = fake_input
    src = b['code']
    lines = src.split('\n')
    tree = ast.parse(src)
    stmts = tree.body
    cells = []
    start = 0  # line index (0-based) where current cell starts
    outs = []
    stopped = False
    def flush_stdout():
        t = buf.getvalue()
        buf.seek(0); buf.truncate()
        if t:
            if outs and outs[-1][0] == 'output': outs[-1][1] += t
            else: outs.append(['output', t])
    for idx, st in enumerate(stmts):
        if stopped: break
        end = st.end_lineno
        old = sys.stdout; sys.stdout = buf
        val = None; err = None
        try:
            if isinstance(st, ast.Expr):
                val = eval(compile(ast.Expression(st.value), '<cell>', 'eval'), NS)
            else:
                exec(compile(ast.Module([st], []), '<cell>', 'exec'), NS)
        except Exception as e:
            err = e
        finally:
            sys.stdout = old
        flush_stdout()
        cut = False
        if err is not None:
            absln = st.lineno
            for fr in traceback.extract_tb(err.__traceback__):
                if fr.filename == '<cell>': absln = fr.lineno
            ln = absln - start  # 1-based within cell
            srcline = lines[absln - 1]
            outs.append(['error', {'etype': type(err).__name__, 'msg': str(err), 'line': ln, 'src': srcline}])
            cut = True
            if not b.get('split'): stopped = True
        elif isinstance(st, ast.Expr) and val is not None:
            if idx == len(stmts) - 1 or b.get('split'):
                r = repr(val)
                if isinstance(val, (set, frozenset)):
                    try: r = '{' + ', '.join(repr(x) for x in sorted(val)) + '}'
                    except Exception: pass
                outs.append(['result', r])
                cut = True
        if cut and b.get('split') and idx < len(stmts) - 1:
            # trailing comment lines on the same statement already included
            cells.append({'src': '\n'.join(lines[start:end]).strip('\n'), 'outs': outs})
            start = end; outs = []
            while start < len(lines) and not lines[start].strip(): start += 1
    src_rest = '\n'.join(lines[start:]).strip('\n')
    if src_rest.strip():
        cells.append({'src': src_rest, 'outs': outs})
    elif cells:
        cells[-1]['outs'] += outs
    for c in cells:
        for o in c['outs']:
            if o[0] == 'output': o[1] = o[1].rstrip('\n')
    return cells
for b in blocks:
    res.append(do_block(b))
_real_print(json.dumps(res, ensure_ascii=False))
