import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
ins = [
("## 二、關係運算子", ex("哪些是 True？用 bool() 檢查", """
print(bool(0), bool(-3), bool(''), bool(' '), bool([]), bool(None))
""")),
("## 三、布林運算子", ex("比較的結果是 True 或 False", """
a, b = 10, 20
print(a == b, a != b, a < b, a >= 10)
print(int('5') > 3)
""")),
("---\n\n## 四、", ex("判斷是不是青少年（13～19 歲）", """
age = int(input('age: '))
print(13 <= age <= 19)
print(age >= 13 and age <= 19)   # 和上面一樣
print(not (age >= 13))
""", "15\n")),
("### if … else …", ex("輸入溫度，超過 30 度就提醒", """
temp = float(input('temp: '))
if temp > 30:
    print('Hot! Drink water.')
print('Done')        # 不內縮 → 不管怎樣都會印
""", "32\n")),
("### if … elif … else …", ex("輸入整數，判斷正數、負數、零（巢狀 if）", """
n = int(input('n: '))
if n >= 0:
    if n == 0:
        print('zero')
    else:
        print('positive')
else:
    print('negative')
""", "-8\n")),
("### ☞ 常犯的錯誤", ex("輸入月份，輸出季節（3～5 春、6～8 夏、9～11 秋、其他冬）", """
m = int(input('month: '))
if 3 <= m <= 5:
    season = 'Spring'
elif 6 <= m <= 8:
    season = 'Summer'
elif 9 <= m <= 11:
    season = 'Autumn'
else:
    season = 'Winter'
print(season)
""", "10\n")),
("---\n\n## 六、", ex("位元運算練習", """
x = 0b1100        # 12
y = 0b1010        # 10
print(x & y, x | y, x ^ y, x << 1, x >> 2)
print(bin(x & y), bin(x | y), bin(x ^ y))
""")),
("### break / continue / else", ex("用 while 印出 10 到 1 倒數", """
n = 10
while n >= 1:
    print(n, end=' ')
    n -= 1
print('Go!')
""")),
("### for 迴圈 + range()", ex("break、continue、else 一起看", """
for i in range(1, 10):
    if i % 2 == 0:
        continue          # 偶數跳過
    if i > 7:
        break             # 大於 7 就離開
    print(i, end=' ')
print()

n = 7
d = 2
while d < n:
    if n % d == 0:
        print(n, 'is not prime')
        break
    d += 1
else:                     # 沒被 break → 才會做
    print(n, 'is prime')
""")),
("---\n\n## 七、", ex("for 迴圈小練習：九九乘法表的 7 那一行、1 到 10 的偶數和", """
for i in range(1, 10):
    print(f'7x{i}={7*i}', end=' ')
print()

total = 0
for i in range(2, 11, 2):
    total += i
print('even sum:', total)
""") + ex("巢狀迴圈印三角形", """
for row in range(1, 5):
    for col in range(row):
        print('*', end='')
    print()
""")),
("---\n\n## 八、", ex("浮點數比較", """
x = 0.1 + 0.2
print(x)
print(x == 0.3)
print(abs(x - 0.3) < 1e-9)
""")),
]
final = "## 九、章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。執行結果裡，提示文字後面的就是使用者輸入的值。\n"
final += prob(1, "輸入四個整數，找最大值、最小值、平均（不能用 max、min）", """
w = int(input('w: '))
x = int(input('x: '))
y = int(input('y: '))
z = int(input('z: '))
max_n = w
min_n = w
for n in (x, y, z):      # ★ 小括號是 tuple，第 7 章會教
    if n > max_n:
        max_n = n
    if n < min_n:
        min_n = n
avg = (w + x + y + z) / 4
print('max:', max_n, 'min:', min_n, 'avg:', avg)
""", "8\n3\n15\n6\n")
final += prob(2, "判斷五位數是不是回文數", """
n = int(input('Enter a 5-digit number: '))
d1 = n // 10000
d2 = n // 1000 % 10
d4 = n // 10 % 10
d5 = n % 10
if d1 == d5 and d2 == d4:
    print('It is a palindrome')
else:
    print('It is not a palindrome')
""", "12321\n")
final += prob(3, "判斷閏年", """
year = int(input('year: '))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, 'is a leap year')
else:
    print(year, 'is not a leap year')
""", "1900\n")
final += prob(4, "輸入 0～6，輸出星期幾", """
day = int(input('dayNumber: '))
if day == 0:
    print('Sunday')
elif day == 1:
    print('Monday')
elif day == 2:
    print('Tuesday')
elif day == 3:
    print('Wednesday')
elif day == 4:
    print('Thursday')
elif day == 5:
    print('Friday')
elif day == 6:
    print('Saturday')
else:
    print('Invalid number')
""", "3\n")
final += prob(5, "用 while 算 1² + 2² + … + 50²", """
k = 1
total = 0
while k <= 50:
    total += k * k
    k += 1
print('total =', total)
""")
final += prob(6, "輸入正整數 n，找出所有因數（有防呆）", """
s = input('n: ')
if s.isdigit() and int(s) > 0:
    n = int(s)
    for m in range(1, n + 1):
        if n % m == 0:
            print(m, end=' ')
    print()
else:
    print('Please input a positive integer.')
""", "30\n")
final += prob(7, "拆位數（不限位數、正負都要處理），每個數字隔四個空白", """
n = int(input('n: '))
sign = ''
if n < 0:
    sign = '-'
    n = -n
divisor = 1
while divisor * 10 <= n:      # 找出最高位是幾位數
    divisor *= 10
first = True
while divisor > 0:
    digit = n // divisor % 10
    if first:
        print(sign + str(digit), end='')
        first = False
    else:
        print('    ' + str(digit), end='')
    divisor //= 10
print()
""", "-1234\n")
final += prob(8, "費氏數列：輸入 n，輸出第 n 項（從第 0 項開始）", """
n = int(input('n: '))
a, b = 0, 1
for i in range(n):
    a, b = b, a + b
print(f'F({n}) =', a)
""", "8\n")
final += prob(9, "一直輸入 n 算 n!，輸入 0 結束（要驗證非負整數）", """
while True:
    s = input('n: ')
    if not s.isdigit():
        print('Please input a nonnegative integer.')
        continue
    n = int(s)
    if n == 0:
        break
    f = 1
    for i in range(1, n + 1):
        f *= i
    print(f'{n}! = {f}')
print('Bye')
""", "5\nabc\n10\n0\n")
final += prob(10, "一直輸入成績，輸入 -1 結束，輸出平均", """
total = 0
count = 0
while True:
    grade = int(input('grade: '))
    if grade == -1:
        break
    total += grade
    count += 1
if count > 0:
    print('average:', total / count)
""", "90\n75\n88\n-1\n")
final += prob(11, "輸入 n，找出 1～n 的所有質數", """
n = int(input('n: '))
for num in range(2, n + 1):
    is_prime = True
    d = 2
    while d * d <= num:          # ★ 只要試到根號 num 就夠了
        if num % d == 0:
            is_prime = False
            break
        d += 1
    if is_prime:
        print(num, end=' ')
print()
""", "50\n")
final += prob(12, "完全數、過剩數、虧數（講義 Code Listing 2.15）", """
top_num = int(input('What is the upper number for the range: '))
number = 2
while number <= top_num:
    sum_of_divisors = 0
    for divisor in range(1, number):
        if number % divisor == 0:
            sum_of_divisors += divisor
    if number == sum_of_divisors:
        print(number, 'is perfect')
    elif number < sum_of_divisors:
        print(number, 'is abundant')
    else:
        print(number, 'is deficient')
    number += 1
""", "12\n")
final += prob(13, "用 1、2、3、4 組成不重複的三位數，並算總數", """
count = 0
for a in range(1, 5):
    for b in range(1, 5):
        for c in range(1, 5):
            if a == b or b == c or a == c:
                continue
            print(a * 100 + b * 10 + c, end=' ')
            count += 1
print()
print('total:', count)
""")
final += prob(14, "a+100 和 a+268 都是完全平方數，找出 1～100000 的 a", """
import math
for a in range(1, 100001):
    x = int(math.sqrt(a + 100))
    y = int(math.sqrt(a + 268))
    if x * x == a + 100 and y * y == a + 268:
        print(a)
""")
final += prob(15, "用級數算 e = 1 + 1/1! + 1/2! + … + 1/n!", """
n = int(input('input n: '))
e = 1
fact = 1
for i in range(1, n + 1):
    fact *= i
    e += 1 / fact
print('e =', e)
""", "8\n")
final += prob(16, "巢狀 for 印出倒三角形", """
n = 5
for row in range(n, 0, -1):
    print(' ' * (n - row) + '*' * row)
""")
apply('/mnt/project-files/notes/ch02_流程控制.md', ins, '練習題', final)
print('ok')
