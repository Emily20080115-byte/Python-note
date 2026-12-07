import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
p='/mnt/project-files/notes/ch01_開始.md'
s=open(p).read()
t3 = ex("一步一步改進：先印原始百分比，再用 int(x + 0.5) 四捨五入，最後用 sep='' 和 f-string 讓 % 黏在數字後面", """
males = int(input("Enter number of males:"))
females = int(input("Enter number of females:"))

per_male = males / (males + females) * 100
per_female = females / (males + females) * 100

print('Percent males:', per_male, '%')
print('Percent females:', per_female, '%')

per_male_int = int(per_male + 0.5)          # 四捨五入
per_female_int = int(per_female + 0.5)

print('Percent males: ', per_male_int, '%', sep='')
print(f'Percent females: {per_female_int}%')
""", "25\n60\n", title='💻 老師課堂的寫法') + """
- ⚠ 老師示範過的錯誤：只寫 `int(per_male)` 會**直接砍掉小數** → 70.588… 變成 70（應該是 71）
- `print(..., '%')` 逗號中間會自動空一格 → `29 %`；加 `sep=''` 才會變 `29%`
- ⚠ 老師的 f-string 那行一開始寫成 `print(f'Percent males: {per_male_int}', '%', sep='')`，雖然結果一樣，但 f-string 直接把 `%` 寫在字串裡最簡單

"""
t5 = ex("用同一個變數 r 存「剩下的錢」", """
price = int(input('price:'))
r = 100 - price
c50 = r // 50
r = r % 50

c10 = r // 10
r = r % 10

c5 = r // 5
c1 = r % 5

print('c50', c50)
print('c10', c10)
print('c5', c5)
print('c1', c1)
""", "21\n", title='💻 老師課堂的寫法') + "\n"
for anc, add in (("### 練習 4　", t3), ("### 練習 6　", t5)):
    assert s.count(anc)==1
    s=s.replace(anc, add.strip('\n')+'\n\n'+anc)
open(p,'w').write(s); print('ok')
