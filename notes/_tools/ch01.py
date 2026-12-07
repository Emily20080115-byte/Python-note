import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
ins = [
("### print()", ex("輸入名字和年齡，印出一句問候",
"""
name = input('Name: ')
age = int(input('Age: '))
print('Hi', name + ',', 'next year you will be', age + 1)
""", "Amy\n18\n")),
("---\n\n## 五、", ex("用 sep 和 end 控制輸出格式",
"""
print(2026, 12, 7, sep='/')
print('A', end=' ')
print('B', end='!\\n')
print('Line1\\nLine2')
""")),
("### 命名規則", ex("猜猜看每一行執行完 x 是多少",
"""
x = 3
x = x * 2      # 6
x = x + x      # 12
x += 1         # 13
print(x)
""")),
("---\n\n## 六、", "> **✏️ 小例題**　下面哪些變數名稱是合法的？\n> `my_age`、`2nd_place`、`_temp`、`class`、`total-sum`、`Total`\n>\n> 答：合法的是 `my_age`、`_temp`、`Total`。`2nd_place` 數字開頭 ✗、`class` 是保留字 ✗、`total-sum` 有減號 ✗\n"),
("### 型態轉換", ex("猜猜看印出什麼型態",
"""
print(type(10), type(10.0), type('10'), type(10 > 3))
""")),
("---\n\n## 七、", ex("同樣是 7 和 3，不同型態結果差很多",
"""
print(int('7') + 3)
print('7' + '3')       # 字串相加 = 接起來
print('7' * 3)         # 字串乘數字 = 重複
print(float('7') / 2)
""")),
("### 四捨五入 round()", ex("一次比較 / // % **",
"""
a, b = 17, 5
print(a / b, a // b, a % b, a ** 2)
print(-17 // 5, -17 % 5)    # ★ 負數的 // 往小的方向取整
""")),
("---\n\n## 八、", ex("round 和 f-string 取小數",
"""
x = 2 / 3
print(x)
print(round(x, 2))
print(f'{x:.3f}')
print(f'{1234.5:,.1f}')   # ★ 千分位 + 小數 1 位
""")),
]
final = "## 九、章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。執行結果裡，`input` 提示後面的就是使用者輸入的值。\n"
final += prob(1, "輸入兩個整數，相加後輸出", """
a = int(input('a: '))
b = int(input('b: '))
print('a + b =', a + b)
""", "12\n30\n")
final += prob(2, "輸入矩形的寬和高，計算面積", """
width = float(input('width: '))
height = float(input('height: '))
area = width * height
print('area =', area)
""", "3\n4.5\n")
final += prob(3, "輸入男生和女生人數，輸出百分比（四捨五入到整數）", """
males = int(input('Enter number of males:'))
females = int(input('Enter number of females:'))
total = males + females
p_male = round(males / total * 100)
p_female = round(females / total * 100)
print(f'Percent males: {p_male}%')
print(f'Percent females: {p_female}%')
""", "7\n13\n")
final += prob(4, "拆五位數：輸入 42139，每個數字中間隔三個空白輸出", """
n = int(input('Enter a five-digit number: '))
d1 = n // 10000
d2 = n // 1000 % 10
d3 = n // 100 % 10
d4 = n // 10 % 10
d5 = n % 10
print(d1, d2, d3, d4, d5, sep='   ')
""", "42139\n", note="`n // 1000` 先砍掉後三位變 42，再 `% 10` 取個位得 2，其他位數同理")
final += prob(5, "找零錢：價格 < 100，付 100 元，找最少的零錢（50、10、5、1）", """
price = int(input('Input Price: '))
change = 100 - price
c50 = change // 50
change = change % 50
c10 = change // 10
change = change % 10
c5 = change // 5
c1 = change % 5
print('50:', c50)
print('10:', c10)
print('5:', c5)
print('1:', c1)
""", "21\n")
final += prob(6, "輸入總秒數，換算成日、時、分、秒", """
total = int(input('Seconds: '))
days = total // 86400
total = total % 86400
hours = total // 3600
total = total % 3600
minutes = total // 60
seconds = total % 60
print(f'{days} day(s), {hours} hour(s), {minutes} minute(s), and {seconds} second(s).')
""", "3667\n")
final += prob(7, "輸入三角形三邊，用海龍公式算面積", """
import math
a = float(input('a: '))
b = float(input('b: '))
c = float(input('c: '))
s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
print(f'area = {area:.2f}')
""", "3\n4\n5\n")
final += prob(8, "★ 輸入圓的半徑，輸出周長和面積（取到小數 2 位）", """
import math
r = float(input('radius: '))
circumference = 2 * math.pi * r
area = math.pi * r ** 2
print(f'circumference = {circumference:.2f}')
print(f'area = {area:.2f}')
""", "10\n")
final += prob(9, "★ 攝氏轉華氏：F = C × 9 / 5 + 32", """
c = float(input('Celsius: '))
f = c * 9 / 5 + 32
print(f'{c} C = {f} F')
""", "36.5\n")
apply('/mnt/project-files/notes/ch01_開始.md', ins, '練習題', final)
print('ok')
