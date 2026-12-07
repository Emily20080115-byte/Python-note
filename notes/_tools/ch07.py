import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
ins = [
("## 三、用迴圈走過 list", ex("list 的索引、切片、修改", """
lst = [10, 'hi', 3.5, True]
print(lst[1], lst[-1], lst[1:3])
lst[0] = 99          # list 可以改
print(lst, len(lst))
""")),
("## 四、常用函式", ex("用 zip 把名字和分數配對", """
names = ['Amy', 'Bob', 'Cindy']
scores = [90, 75, 84]
for name, score in zip(names, scores):
    print(f'{name}: {score}')
""")),
("---\n\n## 五、", ex("min、max、sum 一起用", """
scores = [90, 75, 84, 62]
print(max(scores), min(scores), sum(scores))
print('average:', sum(scores) / len(scores))
""")),
("---\n\n## 六、List 的方法", ex("二維 list：算每一列的總和", """
m = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]
for row in m:
    print(row, sum(row))
print('m[2][0] =', m[2][0])
""")),
("### del 刪除", ex("list 方法練習", """
lst = [3, 1, 4]
lst.append(1)
print(lst)
lst.insert(0, 9)
print(lst)
lst.remove(1)          # 只刪第一個 1
print(lst)
x = lst.pop()          # 刪最後一個並拿回來
print(x, lst)
print(lst.index(4), lst.count(9))
""")),
("---\n\n## 七、排序", ex("一邊走一邊刪的正確做法：建一個新的 list", """
f_lst = ['a_x265.mp4', 'b_x265.mp4', 'c.mp4']
new_lst = []
for f in f_lst:
    if 'x265' not in f:
        new_lst.append(f)
print(new_lst)
""")),
("### 排序 tuple 的 list", ex("sort() 和 sorted() 的差別", """
a = [4, 7, 1, 2]
b = sorted(a)                  # 不改 a
print(a, b)
a.sort(reverse=True)           # 直接改 a
print(a)
words = ['kiwi', 'Cherry', 'apple', 'fig']
print(sorted(words))                  # 大寫比小寫小
print(sorted(words, key=str.lower))   # 忽略大小寫
print(sorted(words, key=len))         # ★ 照長度排
""")),
("---\n\n## 八、", ex("照分數排序學生", """
students = [('Amy', 90), ('Bob', 75), ('Cindy', 84)]
students.sort(key=lambda x: x[1], reverse=True)
for name, score in students:
    print(name, score)
""")),
("### ⚠ 陷阱：`[[1,2,3]] * 3`", ex("複製 vs 同一個", """
a = [1, 2, 3]
b = a          # 同一個
c = a[:]       # 複製
a.append(4)
print(a, b, c)
print(a is b, a is c)
""")),
("---\n\n## 九、Tuple", ex("用 comprehension 建 3x3 全 0 的二維 list", """
grid = [[0] * 3 for i in range(3)]
grid[0][1] = 5
for row in grid:
    print(row)
""")),
("---\n\n## 十、List Comprehension", ex("tuple 的用法", """
point = (3, 4)
x, y = point             # 拆開
print(x, y, point[0], len(point))
t = 1, 2, 3              # 不寫括號也是 tuple
print(t, type(t))
print(type((5)), type((5,)))
""")),
("---\n\n## 十一、", ex("comprehension 練習", """
words = ['apple', 'Banana', 'kiwi', 'Cherry']
print([w.upper() for w in words])
print([w for w in words if len(w) > 4])
print([len(w) for w in words])
nums = '3,8,1,6'
print([int(n) for n in nums.split(',')])
""")),
("---\n\n## 十二、亂數", ex("判斷兩個字是不是字謎", """
def is_anagram(w1, w2):
    a = sorted(w1.lower().replace(' ', ''))
    b = sorted(w2.lower().replace(' ', ''))
    return a == b

print(is_anagram('Silent', 'listen'))
print(is_anagram('they see', 'The eyes'))
print(is_anagram('abc', 'abd'))
""")),
("---\n\n## 十三、", ex("固定 seed，每次跑結果都一樣", """
import random
random.seed(100)
print(random.randint(1, 6), random.randint(1, 6), random.randint(1, 6))
print(random.choice(['rock', 'paper', 'scissors']))
print(random.sample(range(1, 50), 6))
lst = [1, 2, 3, 4, 5]
random.shuffle(lst)
print(lst)
""")),
]
final = "## 十三、章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。亂數的題目有固定 seed，所以結果可以重現。\n"
final += prob(1, "avg_list(lst)：算 float list 的平均", """
def avg_list(lst):
    total = 0
    for x in lst:
        total += x
    return total / len(lst)

print(avg_list([1.5, 2.5, 3.0, 5.0]))
""")
final += prob(2, "輸入兩個 3x3 矩陣，matrix_add 相加後回傳", """
def read_matrix(name):
    m = []
    for i in range(3):
        ln = input(f'{name} row {i}: ')
        m.append([int(n) for n in ln.split(',')])
    return m

def matrix_add(a, b):
    y = []
    for r in range(3):
        row = []
        for c in range(3):
            row.append(a[r][c] + b[r][c])
        y.append(row)
    return y

def print_arr(arr):
    for r in range(3):
        for c in range(3):
            print(f'{arr[r][c]:4d}', end='')
        print()

a = read_matrix('a')
b = read_matrix('b')
print_arr(matrix_add(a, b))
""", "1,2,3\n4,5,6\n7,8,9\n9,8,7\n6,5,4\n3,2,1\n")
final += prob(3, "has_dups(lst)：有沒有重複", """
def has_dups(lst):
    result = False
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j]:
                result = True
    return result

print(has_dups([1, 2, 3, 2]))
print(has_dups([1, 2, 3, 4]))
""", note="第 9 章學了 set 之後可以寫成 `len(lst) != len(set(lst))`")
final += prob(4, "Two Sum：找出相加等於 target 的兩個 index", """
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
""")
final += prob(5, "找 n 的因數（不含 1 和自己），由大到小", """
n = int(input('n: '))
factors = []
for d in range(2, n):
    if n % d == 0:
        factors.append(d)
factors.sort(reverse=True)
print(factors)
""", "36\n")
final += prob(6, "兩個 list 交錯合併", """
def alternate(lst1, lst2):
    result = []
    short = min(len(lst1), len(lst2))
    for i in range(short):
        result.append(lst1[i])
        result.append(lst2[i])
    result.extend(lst1[short:])
    result.extend(lst2[short:])
    return result

print(alternate([1, 2, 3], [4, 5, 6, 7, 8]))
""")
final += prob(7, "費氏數列：回傳所有 ≤ n 的數", """
def fib_list(n):
    result = [0, 1]
    while result[-1] + result[-2] <= n:
        result.append(result[-1] + result[-2])
    return result

print(fib_list(6))
print(fib_list(1))
print(fib_list(50))
""")
final += prob(8, "機器人移動：UP/DOWN/LEFT/RIGHT，輸入 # 結束，算離原點距離", """
import math
x, y = 0, 0
while True:
    line = input()
    if line == '#':
        break
    direction, steps = line.split()
    steps = int(steps)
    if direction == 'UP':
        y += steps
    elif direction == 'DOWN':
        y -= steps
    elif direction == 'LEFT':
        x -= steps
    elif direction == 'RIGHT':
        x += steps
print(round(math.sqrt(x ** 2 + y ** 2)))
""", "UP 5\nDOWN 3\nLEFT 3\nRIGHT 2\n#\n")
final += prob(9, "用 comprehension 找出字串裡的母音", """
s = input('s: ')
vowels = [c for c in s if c in 'aeiou']
print(vowels)
""", "statements\n")
final += prob(10, "transpose：3x3 矩陣轉置", """
def transpose(A):
    for i in range(3):
        for j in range(i + 1, 3):      # 只換右上半部，不然會換回來
            A[i][j], A[j][i] = A[j][i], A[i][j]

A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transpose(A)                           # list 可變，函式裡改了外面也會變
for row in A:
    print(row)
""")
final += prob(11, "巴斯卡三角形", """
height = int(input('height: '))
triangle = []
for i in range(height):
    row = [1] * (i + 1)
    for j in range(1, i):
        row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
    triangle.append(row)
for i, row in enumerate(triangle):
    print(' ' * (height - i - 1) * 2, end='')
    for n in row:
        print(f'{n:4d}', end='')
    print()
""", "6\n")
final += prob(12, "唯一單字（忽略大小寫、去掉標點）", """
import string
line = 'If you have money, show me the MONEY.'
unique = []
for word in line.split():
    word = word.lower().strip(string.punctuation)
    if word not in unique:
        unique.append(word)
print(unique)
""")
final += prob(13, "猜數字 1～1000", """
import random
random.seed(7)
answer = random.randint(1, 1000)
print('I have a number between 1 and 1000.')
while True:
    guess = int(input('Your guess: '))
    if guess < answer:
        print('Too low. Try again.')
    elif guess > answer:
        print('Too high. Try again.')
    else:
        print('Excellent! You guessed the number!')
        break
""", "500\n250\n330\n340\n332\n", note="正式寫的時候不要固定 seed，這裡只是為了讓結果固定")
final += prob(14, "樂透：01～49 選 6 個不重複號碼", """
import random
random.seed(2026)
numbers = random.sample(range(1, 50), 6)
numbers.sort()
print([f'{n:02d}' for n in numbers])
""")
final += prob(15, "丟骰子 10000 次，統計每一面的次數", """
import random
random.seed(1)

def dice_roll():
    return random.randint(1, 6)

counts = [0] * 7            # 用 index 1～6，index 0 不用
for i in range(10000):
    counts[dice_roll()] += 1
for face in range(1, 7):
    print(face, counts[face], f'{counts[face] / 10000:.2%}')
""")
final += prob(16, "不公平骰子：win_num 出現機率是其他面的 3 倍", """
import random
random.seed(1)

def dice_roll(win_num):
    r = random.randint(1, 8)
    if r > 6:                # 7、8 也算 win_num
        r = win_num
    return r

counts = [0] * 7
for i in range(8000):
    counts[dice_roll(6)] += 1
print(counts[1:])
""")
final += prob(17, "AB 遊戲：判斷幾 A 幾 B", """
def check(answer, guess):
    a = 0
    b = 0
    for i in range(4):
        if guess[i] == answer[i]:
            a += 1
        elif guess[i] in answer:
            b += 1
    return f'{a}A{b}B'

print(check('5137', '1234'))
print(check('5137', '5173'))
print(check('5137', '5137'))
""", note="完整遊戲：用 `random.sample('0123456789', 4)` 產生不重複答案，再用 while 一直猜到 4A")
apply('/mnt/project-files/notes/ch07_串列與元組.md', ins, '練習題', final)
print('ok')
