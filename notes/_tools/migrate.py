import re, sys, json, subprocess, os
N='/mnt/project-files/notes/'
A="a.txt"
O = {  # key: 'chXX:line'
 'ch01:97': dict(inputs=['5']),
 'ch01:121': dict(inputs=['100']),
 'ch01:257': dict(split=True),
 'ch02:90': 'syntax', 'ch02:197': 'syntax', 'ch02:324': 'syntax',
 'ch02:129': dict(inputs=['7'], rep=[('    result = "even"','    result = "even"\nprint(result)')]),
 'ch02:162': dict(inputs=['85']),
 'ch02:282': dict(inputs=['80','90','70','-1']),
 'ch02:418': dict(rep=[('if abs','x = 0.1 + 0.2\ny = 0.3\nif abs')]),
 'ch02:444': dict(split=True, rep=[('# 左右一一對應','# 左右一一對應\nprint(a, b)'),('# 連鎖指定，由右往左','# 連鎖指定，由右往左\nprint(a, b)')]),
 'ch03:150': dict(split=True), 'ch03:275': dict(split=True),
 'ch03:295': dict(split=True, rep=[("→ 'slam'","→ 'slam'\nnew")]),
 'ch03:373': dict(split=True, rep=[('⚠ 個數要一樣','⚠ 個數要一樣\nprint(first, last)')]),
 'ch03:407': dict(inputs=["Madam, I'm Adam"]),
 'ch03:475': dict(split=True),
 'ch05:135': 'syntax',
 'ch05:221': dict(inputs=['-3']),
 'ch06:60': dict(files={'my_file.txt':'Hello Python\n'}, rep=[('# 檔名（路徑）, 模式','# 檔名（路徑）, 模式\nprint(my_file.read())\nmy_file.close()')]),
 'ch06:77': dict(rep=[('fout.close()',"fout.close()\nprint(open('test.txt').read())   # 讀回來看看")]),
 'ch06:127': dict(files={'numbers.txt':'80\n90\n75\n'}),
 'ch06:174': dict(files={'a.txt':'Hello\nWelcome\nHow is today...\n'}),
 'ch06:220': dict(files={'eggs.csv':'spam,eggs,ham\n1,2,3\n'}, rep=[("        cols = line.strip().split(',')","        cols = line.strip().split(',')\n        print(cols)")]),
 'ch06:315': 'syntax',
 'ch06:384': dict(files={'numbers.txt':'80\n90\n80x\n75\n'}),
 'ch07:23': dict(split=True), 'ch07:107': dict(split=True), 'ch07:412': dict(split=True),
 'ch07:113': dict(inputs=['1,2,3','4,5,6','7,8,9']),
 'ch07:166': dict(split=True, rep=[('# [1, 2, 9, 3]','# [1, 2, 9, 3]\na')]),
 'ch07:203': dict(split=True, rep=[('1234.5]   可以刪一段','1234.5]   可以刪一段\na'),('# [1, 66.25, 333, 333, 1234.5]','# [1, 66.25, 333, 333, 1234.5]\na'),('清空','清空\na'),('再用 a 會 NameError','再用 a 會 NameError\na')]),
 'ch07:276': dict(rep=[('# 預設照第 0 個比','# 預設照第 0 個比\nprint(lst)'),('# 照第 1 個比','# 照第 1 個比\nprint(lst)')]),
 'ch07:347': dict(rep=[('# 裡面是數字就沒問題','# 裡面是數字就沒問題\na[1] = 5\nprint(a)')]),
 'ch07:450': dict(inputs=['hello','Listen Silent']),
 'ch09:18': dict(split=True), 'ch09:29': dict(split=True), 'ch09:74': dict(split=True),
 'ch09:138': dict(rep=[('        count[w] = 1         # 第一次出現 → 設成 1','        count[w] = 1         # 第一次出現 → 設成 1\nprint(count)'),('    count[w] += 1\n\n','    count[w] += 1\nprint(count)\n\n'),('count = Counter(word_list)','count = Counter(word_list)\nprint(count)')]),
 'ch09:161': dict(split=True, rep=[('c.most_common()[:-n-1:-1]','n = 2\nc.most_common()[:-n-1:-1]')]),
 'ch09:198': dict(split=True), 'ch09:225': dict(split=True), 'ch09:254': dict(split=True),
 'ch09:304': dict(split=True), 'ch09:398': dict(split=True),
}
def strip_pfx(l):
    m = re.match(r'^(>\s?)', l); return (m.group(1) if m else ''), (l[len(m.group(1)):] if m else l)
def fence(cls, body, pfx):
    return [pfx + '```' + cls] + [pfx + x if (pfx and x) else (pfx.rstrip() if pfx else x) for x in body.split('\n')] + [pfx + '```', pfx.rstrip()]
def filesmd(files, pfx):
    o=[]
    for n,c in files.items():
        o += [pfx+f'資料檔 `{n}` 的內容：', pfx.rstrip()] + fence('text', c.rstrip('\n'), pfx) + [pfx.rstrip()]
    return o
for f in sorted(os.listdir(N)):
    if not re.match(r'ch\d\d.*\.md$', f): continue
    ch = f[:4]
    L = open(N+f).read().split('\n')
    # pass 1: find blocks
    items=[]; i=0
    while i < len(L):
        pfx, t = strip_pfx(L[i])
        if t.strip()=='```python':
            j=i+1
            while strip_pfx(L[j])[1].strip()!='```': j+=1
            code='\n'.join(strip_pfx(x)[1] for x in L[i+1:j])
            k=j+1
            while k<len(L) and strip_pfx(L[k])[1].strip()=='': k+=1
            if k<len(L) and '執行結果' in strip_pfx(L[k])[1]:
                m=k+1
                while strip_pfx(L[m])[1].strip()!='```text': m+=1
                e=m+1
                while strip_pfx(L[e])[1].strip()!='```': e+=1
                out='\n'.join(strip_pfx(x)[1] for x in L[m+1:e])
                items.append(dict(s=i,e=e,pfx=pfx,kind='have',code=code,out=out))
                i=e+1; continue
            key=f'{ch}:{i+1}'
            ov=O.get(key, {})
            if ov=='syntax':
                items.append(dict(s=i,e=j,pfx=pfx,kind='syntax',code=code))
            else:
                for a,b in ov.get('rep',[]):
                    assert a in code, (key,a); code=code.replace(a,b,1)
                items.append(dict(s=i,e=j,pfx=pfx,kind='run',code=code,ov=ov,key=key))
            i=j+1; continue
        i+=1
    runs=[it for it in items if it['kind']=='run']
    d=f'/tmp/nb/run_{ch}'; os.makedirs(d,exist_ok=True)
    payload=[dict(code=it['code'],inputs=it['ov'].get('inputs'),split=it['ov'].get('split'),files=it['ov'].get('files')) for it in runs]
    p=subprocess.run(['python3','-I','/tmp/nb/runner.py'],input=json.dumps(payload),capture_output=True,text=True,cwd=d,env={'PYTHONHASHSEED':'0','PATH':'/usr/bin'})
    if p.returncode: print(p.stderr); sys.exit(1)
    res=json.loads(p.stdout)
    for it,cells in zip(runs,res): it['cells']=cells
    # pass 2: rebuild
    outL=[]; last=0
    for it in items:
        outL += L[last:it['s']]; pfx=it['pfx']
        if it['kind']=='have':
            outL += fence('python', it['code'], pfx) + fence('output', it['out'], pfx)
        elif it['kind']=='syntax':
            outL += fence('syntax', it['code'], pfx)
        else:
            if it['ov'].get('files'): outL += filesmd(it['ov']['files'], pfx)
            for ci,c in enumerate(it['cells']):
                outL += fence('python', c['src'], pfx)
                for kind,v in c['outs']:
                    if kind=='error':
                        tb=('-'*75+'\n'+f"{v['etype']:<42}Traceback (most recent call last)\n"+f"Cell In[@], line {v['line']}\n----> {v['line']} {v['src']}\n\n{v['etype']}: {v['msg']}")
                        outL += fence('error', tb, pfx)
                    else: outL += fence(kind, v, pfx)
        last=it['e']+1
    outL += L[last:]
    open(f'/tmp/nb/new/{f}','w').write('\n'.join(outL))
    print(f, len(items), 'run', len(runs))
