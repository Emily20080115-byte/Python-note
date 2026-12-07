import sys; sys.path.insert(0,'/tmp/nb')
from nblib import *
p='/mnt/project-files/notes/ch03_04_演算法與字串.md'
s=open(p).read()
perf = """
> **📝 老師紅字：效能（Performance）投影片**
>
> - 「Binary Search Algorithm is **O(log n)**」底下畫紅線 → 二分搜尋**很快**
> - 右上角寫 **O(n)**：拿來對照的是**線性搜尋**（從頭一個一個比），資料有 n 筆最多比 n 次
> - 圖上畫的箭頭：要找 **23**，第一次看中間 M=4（16）→ 23 比較大，**只留右半邊**；第二次 M=7（56）→ 23 比較小，**只留左半邊**；第三次 M=5 → 找到！
> - ☞ 每次都**砍掉一半**，所以 1000 筆最多只要比 10 次左右

![二分搜尋找 23 的過程（★ 依老師紅字重畫）](img/ch03_04/bsearch.png)
*圖：二分搜尋找 23 的過程（★ 依老師紅字重畫）*

![O(n) 和 O(log n) 差多少（★ 自己畫的）](img/ch03_04/bigo.png)
*圖：O(n) 和 O(log n) 差多少（★ 自己畫的）*
""" + ex("★ 二分搜尋寫成程式（講義只有圖，程式是補充）", """
data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]   # ⚠ 一定要先排好序
target = 23
L, H = 0, len(data) - 1
found = -1
while L <= H:
    M = (L + H) // 2                   # 中間的位置
    print(f'L={L} H={H} M={M} data[M]={data[M]}')
    if data[M] == target:
        found = M
        break
    elif data[M] < target:             # 目標比較大 → 往右半邊找
        L = M + 1
    else:                              # 目標比較小 → 往左半邊找
        H = M - 1
print('found at index', found)
""") + "\n"
s = insert_before(s, '3. **可讀性**（Readability）', '')  # sanity: anchor exists
s = s.replace(perf.strip()[:0], '')
anchor = '3. **可讀性**（Readability）'
# 放在「二、程式碼品質四大重點」整段之後（下一個 ## 前）
s = insert_before(s, '## 三、☞ 可讀性', perf)
slice_md = """
> **📝 老師紅字：Slicing with a step 投影片**
>
> - 在 `hello_str[::-1]` 旁邊寫「**-1 負代表反轉、倒退**」
> - step 是**正的** → 由左往右拿；step 是**負的** → **由右往左**倒著拿
> - `[::-1]` → 每次退 1 格 = 整個字串反過來；`[::-2]` → 倒著走、每次退 2 格

""" + cells("""
hello_str = "Hello World"
hello_str[::2]
hello_str[::3]
hello_str[::-1]
hello_str[::-2]
""", split=True) + "\n- ★ 負的 step 時，start 不寫 = 從**最後一個**開始，finish 不寫 = 走到**最前面**\n"
s = insert_before(s, '> **✏️ 小例題**　切片練習', slice_md)
teach = """
> **💻 老師課堂的寫法**　練習 1、2 老師在 Jupyter 上的寫法

""" + cells("""
date = input('mmddyyyy')
m = date[:2]
d = date[2:4]
y = date[4:]
print(f'{y}/{m}/{d}')
""", ['06302021']) + """
- 用切片拆成月、日、年，再用 f-string 組回去，`/` 直接寫在字串裡

""" + cells("""
s1 = 'abc'
s2 = 'uvwxyz'
s3 = ''

s1_len = len(s1)
s2_len = len(s2)
min_len = min(s1_len, s2_len)
for i in range(min_len):
    s3 = s3 + s1[i] + s2[i]

print(s3)
""") + """
- 第一版只跑到**短的那個的長度**，所以 s2 多出來的 `xyz` 還沒接上
- 老師接著把 s1、s2 對調，並補上「剩下的接在後面」：

""" + cells("""
s1 = 'uvwxyz'
s2 = 'abc'
s3 = ''

s1_len = len(s1)
s2_len = len(s2)
min_len = min(s1_len, s2_len)
for i in range(min_len):
    s3 = s3 + s1[i] + s2[i]

print(s3)
if min_len==s1_len:          # s1 比較短 → 接 s2 剩下的
    s3 += s2[min_len:]
else:                        # s2 比較短 → 接 s1 剩下的
    s3 += s1[min_len:]
print(s3)
""") + """
- ☞ 重點：`s2[min_len:]` = 從 min_len 切到最後 = **剩下沒用到的部分**
- ★ 練習 2 的答案寫成 `s3 += s1[short_len:] + s2[short_len:]`，不用 if：短的那個切出來是空字串 `''`，加了也沒差

"""
s = insert_before(s, '### 練習 3　列出字串中任意三個字元的排列', teach)
open(p,'w').write(s)
