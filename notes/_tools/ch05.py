import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
ins = [
("---\n\n## 三、呼叫函式", ex("寫一個函式，算長方形面積", """
def rect_area(width, height):
    return width * height

print(rect_area(3, 4))
a = rect_area(2.5, 2)
print(a)
""")),
("---\n\n## 四、return", ex("函式可以呼叫別的函式", """
def square(x):
    return x * x

def sum_of_squares(a, b):
    return square(a) + square(b)

print(sum_of_squares(3, 4))
""")),
("### 一次回傳多個值", ex("沒有 return 的函式會回傳 None", """
def say_hi(name):
    print('Hi', name)

result = say_hi('Amy')
print(result)
""")),
("---\n\n## 五、寫函式的準則", ex("一次回傳商和餘數", """
def div_mod(a, b):
    return a // b, a % b

q, r = div_mod(17, 5)
print('quotient:', q, 'remainder:', r)
q, _ = div_mod(100, 7)      # 只要商
print(q)
""")),
("### ⚠ 變數可能沒被定義", ex("全域和區域變數猜猜看", """
count = 0              # 全域

def add_one():
    count = 100        # 區域，和外面的 count 無關
    count += 1
    return count

print(add_one())
print(count)           # 外面的 count 沒變
""")),
("---\n\n## 七、預設參數", ex("★ 想在函式裡改全域變數要用 global（盡量少用）", """
total = 0

def add(n):
    global total
    total += n

add(5)
add(3)
print(total)
""")),
("---\n\n## 八、", ex("預設參數：印出一條線", """
def line(ch='-', n=10):
    print(ch * n)

line()
line('*')
line(n=5)
line('=', 20)
""")),
]
final = "## 八、章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。☞ 函式只負責計算和 return，印東西交給主程式。\n"
final += prob(1, "is_prime(n)：判斷質數，只回傳 True／False", """
def is_prime(n):
    result = n > 1                # 1 不是質數
    d = 2
    while d * d <= n:
        if n % d == 0:
            result = False
            break
        d += 1
    return result

for x in [1, 2, 9, 17, 97]:
    print(x, is_prime(x))
""")
final += prob(2, "利用 is_prime，印出 2～n 的質數，用逗號隔開", """
def is_prime(n):
    result = n > 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            result = False
            break
        d += 1
    return result

def main():
    n = int(input('n: '))
    primes = ''
    for i in range(2, n + 1):
        if is_prime(i):
            if primes != '':
                primes += ', '
            primes += str(i)
    print(primes)

main()
""", "30\n")
final += prob(3, "數字反轉（不能轉字串，正負都要處理）", """
def reverse_digits(n):
    sign = 1
    if n < 0:
        sign = -1
        n = -n
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return sign * result

print(reverse_digits(7631))
print(reverse_digits(531))
print(reverse_digits(-12345))
""")
final += prob(4, "位數和（可以轉字串）", """
def sum_digits(n):
    total = 0
    for c in str(abs(n)):
        total += int(c)
    return total

print(sum_digits(7631))
""")
final += prob(5, "is_perfect(i)：印出 1～1000 的完全數和它的因數", """
def is_perfect(i):
    total = 0
    for d in range(1, i):
        if i % d == 0:
            total += d
    return total == i

def main():
    for i in range(1, 1001):
        if is_perfect(i):
            factors = []
            for d in range(1, i):
                if i % d == 0:
                    factors.append(d)
            print(i, factors)

main()
""", note="`factors` 是 list（第 7 章），也可以改用字串接起來")
final += prob(6, "Leibniz 公式估計 π，一直輸入 n，輸入 0 結束", """
def leibniz_pi(n):
    total = 0
    for k in range(1, n + 1):
        total += (-1) ** (k + 1) / (2 * k - 1)
    return 4 * total

def main():
    while True:
        s = input('n: ')
        if not s.isdigit():
            print('Please input a nonnegative integer.')
            continue
        n = int(s)
        if n == 0:
            break
        print('Pi =', leibniz_pi(n))

main()
""", "10\n1000\n0\n")
final += prob(7, "★ 寫 max3(a, b, c) 回傳三個數的最大值（不用內建 max）", """
def max2(a, b):
    if a > b:
        result = a
    else:
        result = b
    return result

def max3(a, b, c):
    return max2(max2(a, b), c)

print(max3(3, 9, 5))
print(max3(-1, -7, -3))
""")
final += prob(8, "★ 寫 grade(score) 回傳等第（A～F），預設及格分數 60", """
def grade(score, pass_line=60):
    if score >= 90:
        g = 'A'
    elif score >= 80:
        g = 'B'
    elif score >= 70:
        g = 'C'
    elif score >= pass_line:
        g = 'D'
    else:
        g = 'F'
    return g

print(grade(95), grade(72), grade(65), grade(65, pass_line=70))
""")
final += prob(9, "★ 寫 gcd(a, b) 求最大公因數（輾轉相除法）", """
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(gcd(48, 18))
print(gcd(17, 5))
""")
apply('/mnt/project-files/notes/ch05_函式.md', ins, '練習題', final)
print('ok')
