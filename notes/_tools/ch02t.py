import sys; sys.path.insert(0,'/tmp/nb')
from nblib import *
p='/mnt/project-files/notes/ch02_流程控制.md'
s=open(p).read()
md = """## 九、老師上課的練習（Jupyter 實作）

> **📝 老師紅字：n! 的投影片**
>
> - 題目旁邊寫 **n! = 1·2·3·4·5**：例如 5! 就是 1 乘到 5
> - 「**持續輸入**」被框起來 → 外面要包一個 `while True:`，一直問
> - 「**當 n == 0 結束**」畫底線 → 輸入 0 就 `break`
> - 「**必須驗證 nonnegative**」畫底線 → 負數要提醒使用者，不能算
> - 老師在旁邊寫的架構（☞ 這個架構後面好幾題都一樣，背起來）：

```syntax
while True:
    n = int(input('n:'))
    if n == 0:
        break                # 0 → 結束
    elif n < 0:
        print('n>=0')        # 負數 → 提醒
    else:
        算 n!                # 正常的數 → 計算
```
""" + ex("老師的 n!（用 while，i 從 1 乘到 n）", """
while True:
    n = int(input('n:'))
    if n == 0:
        break
    elif n < 0:
        print('n>=0')
    else:
        i = 1
        f = 1
        while i <= n:
            f = f * i
            i += 1            # ⚠ 忘了這行 → i 永遠是 1 → 無窮迴圈
        print(f'{n}! = {f}')
""", ['5','-3','10','0'], title='💻 老師的程式碼') + """
- 執行時旁邊顯示 `[*]:` 代表**還在執行中**（在等你輸入），跑完才會變成數字 `[5]:`
- ★ 如果出現 `[*]` 一直不結束，通常是**無窮迴圈**，按上面的 ■（Interrupt）或 Kernel → Restart

""" + ex("1! + 2! + … + n!（同一個架構，else 裡面換成用 for 累加）", """
while True:
    n = int(input('n:'))
    if n == 0:
        break
    elif n < 0:
        print('n>=0')
    else:
        total = 0
        f = 1
        for i in range(1, n+1):
            f = f * i         # f 依序是 1!、2!、3!…
            total += f        # 每算出一個階乘就加進 total
        print(total)
""", ['1','3','4','0'], title='💻 老師的程式碼') + """
- 驗算：n = 3 → 1 + 2 + 6 = **9**；n = 4 → 1 + 2 + 6 + 24 = **33**
- ☞ 技巧：**不用每次從頭算階乘**，上一個 f 再乘 i 就是下一個

""" + ex("算 e = 1 + 1/1! + 1/2! + … + 1/n!", """
while True:
    n = int(input('n:'))
    if n == 0:
        break
    elif n < 0:
        print('n>=0')
    else:
        # e
        i = 1
        fi = 1
        e = 1
        while i <= n:
            fi = fi * i
            e = e + 1/fi
            i += 1            # ★ 老師畫面上一開始少了這行（下面說明）
        print(e)
""", ['3','10','0'], title='💻 老師的程式碼') + """
- ⚠ 老師上課的畫面一開始**少了 `i += 1`**，輸入 3 之後就一直 `[*]` 跑不完（i 一直是 1，`i <= n` 永遠成立 → 無窮迴圈），補上這行才得到上面的結果
- n 越大越接近 e = 2.718281828…（n = 10 已經到小數第 7 位）

""" + ex("輸入成績算平均，-1 結束，要檢查 0～100", """
total = 0
count = 0
while True:
    grade = int(input('input grade:'))
    if grade == -1:
        break
    elif 0 <= grade <= 100:      # Python 可以連著比
        total += grade
        count += 1
    else:
        print('invalid grade')

avg = total / count
print('avg=', avg)
""", ['-9','80','90','105','-1'], title='💻 老師的程式碼') + """
- `0 <= grade <= 100` = `0 <= grade and grade <= 100`，★ 很多語言不能這樣寫，Python 可以
- 不合法的成績（-9、105）**不加進去**，也不算次數
- ⚠ 如果一開始就輸入 -1，count 是 0 → `total / count` 會 ZeroDivisionError（★ 可以先 `if count > 0:` 再算）

""" + ex("1234：用 1、2、3、4 組成不重複的三位數", """
for i in range(1,5):
    for j in range(1, 5):
        for k in range(1, 5):
            if i!=j and j!=k and i!=k:
                n = 100*i +j*10 +k
                print(n, end ='   ')
""", title='💻 老師的程式碼') + """
- 和前面「有重複就 continue」相反：老師是寫「**三個都不一樣**才印」，兩種都可以
- `i!=j and j!=k and i!=k`：⚠ 三組都要比，少比 `i!=k` 會出現 121 這種

""" + ex("費氏數列（Fibonacci）：輸入 n，印出第 n 項", """
n = int(input('n:'))
if n>=0:
    a = 0
    b = 1
    i = 1
    while i< n:
        c = a + b
        a, b = b, c
        i += 1
    print(f'{n}-th is {c}')
else:
    print('n>=0')
""", ['9'], title='💻 老師的程式碼') + """
- 每跑一圈：c = a + b，然後 a、b **一起往後移一格**（`a, b = b, c`）
- ⚠ 老師示範時輸入 **0**，結果印出 **`0-th is 34`**，這是錯的！原因：

> **📝 為什麼會印出 34？**
>
> - n = 0（或 1）時 `i < n` 一開始就不成立，**迴圈一次都沒跑** → 這次根本沒算 c
> - 但 Jupyter 的變數會**一直留著**：上一次輸入 9 時算出 c = 34，所以印出舊的 34
> - ☞ 如果是**剛重開 Kernel** 再輸入 0，就會直接出錯（c 從來沒被指定）：

""" + cells("""
n = 0          # 假裝輸入 0，而且是剛重開 Kernel
if n>=0:
    a = 0
    b = 1
    i = 1
    while i< n:
        c = a + b
        a, b = b, c
        i += 1
    print(f'{n}-th is {c}')
""") + ex("★ 修正：迴圈前先讓 c = n（第 0 項是 0、第 1 項是 1，剛好等於 n）", """
for n in [0, 1, 2, 9, 10]:
    a, b = 0, 1
    c = n              # ★ 加這行，n 是 0 或 1 時答案就是 n
    i = 1
    while i < n:
        c = a + b
        a, b = b, c
        i += 1
    print(f'{n}-th is {c}')
""", title='✏️ 小例題') + """
- ☞ 考試前一定要 **Kernel → Restart** 再全部執行一次（講義的考試規定），才能抓到這種「靠舊變數才會對」的錯

""" + ex("星星三角形（巢狀 for）", """
for row in range(1,11):
    for i in range(row):
        print('*', end='')
    print()
""", title='💻 老師的程式碼') + """
- 外層 `row` 決定**第幾列**（1～10），內層印 **row 顆星**
- `end=''` 讓星星**不換行**，內層跑完再用空的 `print()` 換行

> **📝 老師紅字：投影片 81 的圖形 (D)（靠右的三角形）**
>
> - 左邊框起來的部分寫 **space 9、space 8、space 7…**：每一列前面要先印空白
> - 右邊寫 **\\*1、\\*2、\\*3 … \\*10**：星星一列比一列多一顆
> - 最後一列 **space 0、\\*10**，底下寫 **10**（總寬度 10）
> - 規律：第 row 列 = **(10 − row) 個空白 + row 顆星**，空白 + 星星永遠 = 10
> - 老師在右上角寫 `for row in range(1, 11)`：外層一樣跑 1～10

""" + ex("圖形 (D)：先印空白再印星星", """
for row in range(1, 11):
    for i in range(10 - row):     # 空白：9、8、7 … 0 個
        print(' ', end='')
    for i in range(row):          # 星星：1、2、3 … 10 顆
        print('*', end='')
    print()
""", title='✏️ 小例題') + ex("★ 更短的寫法：字串 * 次數", """
for row in range(1, 11):
    print(' ' * (10 - row) + '*' * row)
""", title='✏️ 小例題') + "\n"
s = insert_before(s, '## 九、章末練習', md)
s = s.replace('## 九、章末練習', '## 十、章末練習')
open(p,'w').write(s)
