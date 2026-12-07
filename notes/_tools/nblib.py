import subprocess, json, textwrap, os, tempfile, re
def cells(code, inputs=None, split=False, files=None, pfx=''):
    code = textwrap.dedent(code).strip('\n')
    d = tempfile.mkdtemp(dir='/tmp/nb')
    p = subprocess.run(['python3','-I','/tmp/nb/runner.py'], input=json.dumps([dict(code=code, inputs=inputs, split=split, files=files)]),
                       capture_output=True, text=True, cwd=d, env={'PYTHONHASHSEED':'0','PATH':'/usr/bin'}, timeout=30)
    if p.returncode: raise SystemExit(p.stderr)
    res = json.loads(p.stdout)[0]
    md = ''
    if files:
        for n, c in files.items():
            md += f"資料檔 `{n}` 的內容：\n\n```text\n{c.rstrip()}\n```\n\n"
    for c in res:
        md += f"```python\n{c['src']}\n```\n\n"
        for kind, v in c['outs']:
            if kind == 'error':
                v = ('-'*75+'\n'+f"{v['etype']:<42}Traceback (most recent call last)\n"+f"Cell In[@], line {v['line']}\n----> {v['line']} {v['src']}\n\n{v['etype']}: {v['msg']}")
            md += f"```{kind}\n{v}\n```\n\n"
    if pfx:
        md = '\n'.join((pfx + l) if l else pfx.rstrip() for l in md.rstrip('\n').split('\n')) + '\n'
    return md
def ex(q, code, inputs=None, title='✏️ 小例題', split=False, files=None):
    return f"\n> **{title}**　{q}\n\n" + cells(code, inputs, split, files)
def insert_before(s, anchor, md):
    assert s.count(anchor) == 1, ('anchor', anchor, s.count(anchor))
    i = s.index(anchor)
    return s[:i] + md.strip('\n') + '\n\n' + s[i:]
