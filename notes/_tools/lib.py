import subprocess, textwrap, os, re
PRE = "import builtins as _b\n_i=_b.input\ndef input(p=''):\n    s=_i(p)\n    print(s)\n    return s\n"
def filesmd(files):
    if not files: return ''
    o=''
    for name, content in files.items():
        o += f"\n資料檔 `{name}` 的內容：\n\n```text\n{content.rstrip()}\n```\n"
    return o
def run(code, inp='', cwd=None, files=None):
    d = cwd or '/tmp/ex/run'
    os.makedirs(d, exist_ok=True)
    for name, content in (files or {}).items():
        open(os.path.join(d, name), 'w').write(content)
    p = subprocess.run(['python3', '-I', '-c', PRE + code], input=inp, capture_output=True, text=True, timeout=20, cwd=d)
    if p.returncode != 0:
        raise SystemExit(f'ERROR running:\n{code}\n---\n{p.stderr}')
    return p.stdout.rstrip('\n')
def ex(q, code, inp='', title='✏️ 小例題', files=None, show_out=True):
    code = textwrap.dedent(code).strip('\n')
    out = run(code, inp, files=files)
    md = f"\n> **{title}**　{q}\n" + filesmd(files) + f"\n```python\n{code}\n```\n"
    if show_out:
        md += f"\n執行結果：\n\n```text\n{out}\n```\n"
    return md
def prob(n, q, code, inp='', files=None, note=''):
    code = textwrap.dedent(code).strip('\n')
    out = run(code, inp, files=files)
    md = f"\n### 練習 {n}　{q}\n" + filesmd(files) + f"\n```python\n{code}\n```\n\n執行結果：\n\n```text\n{out}\n```\n"
    if note: md += f"\n- {note}\n"
    return md
def apply(path, inserts, final_heading_keyword, final_md):
    s = open(path).read()
    for anchor, md in inserts:
        if anchor not in s: raise SystemExit('anchor not found: ' + anchor)
        if s.count(anchor) != 1: raise SystemExit('anchor not unique: ' + anchor)
        # insert after the full line/block containing anchor
        idx = s.index(anchor)
        s = s[:idx] + md.strip('\n') + '\n\n' + s[idx:]
    # replace final section
    m = [mm.start() for mm in re.finditer(r'^## .*' + final_heading_keyword + r'.*$', s, re.M)]
    if not m: raise SystemExit('final heading not found')
    s = s[:m[-1]] + final_md.lstrip('\n')
    open(path, 'w').write(s)
