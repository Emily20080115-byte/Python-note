import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
ins = [
("## 五、解題技巧", ex("可讀性：把擠在一起的程式改好讀", """
# ✗ 不好讀：print 裡做複雜運算
a=3;b=4;print((a*a+b*b)**0.5)

# ✓ 好讀：先算好存進有意義的變數，再 print
side_a = 3
side_b = 4
hypotenuse = (side_a ** 2 + side_b ** 2) ** 0.5
print(hypotenuse)
""")),
("### 字元 ↔ 數字", ex("跳脫字元", """
print('He said "Hi"\\tand left.')
print('It\\'s 5 o\\'clock')
print('C:\\\\new\\\\file.txt')
""")),
("---\n\n## 二、索引", ex("大小寫字母轉換：用 ord 和 chr", """
c = 'g'
print(ord(c), ord('a'), ord(c) - ord('a'))   # g 是第 6 個字母（從 0 算）
print(chr(ord(c) - 32))                      # 小寫 - 32 = 大寫
print(chr(ord('A') + 25))
""")),
("### 切片 `s[start : finish : step]`", ex("索引練習", """
s = 'Python'
print(s[0], s[5], s[-1], s[-6])
print(len(s), s[len(s) - 1])
""")),
("---\n\n## 三、用迴圈", ex("切片練習", """
s = 'abcdefghij'
print(s[2:5])
print(s[:3], s[7:])
print(s[-3:])
print(s[1:8:3])
print(s[::-1])
print(s[100:])    # ★ 切片超出範圍不會錯，只是空字串
""")),
("---\n\n## 四、字串運算", ex("數一數字串裡有幾個數字、幾個字母", """
s = 'abc123xy9'
digits = 0
letters = 0
for c in s:
    if c.isdigit():
        digits += 1
    elif c.isalpha():
        letters += 1
print('digits:', digits, 'letters:', letters)
""") + ex("enumerate：找出所有 'a' 的位置", """
s = 'banana'
for i, c in enumerate(s):
    if c == 'a':
        print(i, end=' ')
""")),
("### 字串比較", ex("+、*、in", """
line = '=' * 10
print(line)
name = 'Amy'
print('Hello, ' + name + '!')
print('my' in 'Amy', 'am' in 'Amy')    # ★ 大小寫不同
""")),
("### ☞ 字串不可變", ex("字串比較的結果", """
print('apple' < 'banana', 'Zoo' < 'apple', 'abc' < 'abcd', '10' < '9')
""")),
("---\n\n## 五、函式 vs 方法", ex("把字串第一個字改成大寫（字串不能改 → 組新的）", """
s = 'hello'
new_s = s[0].upper() + s[1:]
print(s, new_s)
""")),
("### split 和 join", ex("常用方法一次看", """
s = '  Hello World  '
t = s.strip()
print('[' + t + ']')
print(t.upper(), t.lower())
print(t.find('o'), t.find('o', 5), t.find('z'))
print(t.replace('World', 'Python'))
print(t.startswith('He'), t.endswith('!'))
print(t.count('l'))       # ★ count：出現幾次
""")),
("### string 模組的常數", ex("split 後用多個變數接", """
date = '2026-12-07'
y, m, d = date.split('-')
print(d + '/' + m + '/' + y)
words = 'I love Python'.split()
print(words, len(words))
print('_'.join(words))
""")),
("---\n\n## 六、格式化輸出", ex("去掉標點符號", """
import string
s = 'hello, friend!... welcome.'
for p in string.punctuation:
    s = s.replace(p, '')
print(s)
""")),
("### f-string", ex("用 format 印出整齊的表格", """
for i in range(1, 5):
    print('{:>3d} --> {:>4d}'.format(i, i ** 3))
""")),
("---\n\n## 七、", ex("f-string 對齊成績單", """
names = ['Amy', 'Bob', 'Christina']
scores = [95.5, 78, 88.25]
for i in range(3):
    print(f'{names[i]:<10}|{scores[i]:>7.2f}')
""")),
]
final = "## 七、章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。\n"
final += prob(1, "日期 mmddyyyy 轉成 yyyy/mm/dd", """
s = input('date (mmddyyyy): ').strip()
mm = s[:2]
dd = s[2:4]
yyyy = s[4:]
print(yyyy + '/' + mm + '/' + dd)
""", "09082010\n")
final += prob(2, "交錯字元：s1、s2 輪流取字元，長的剩下的接在後面", """
s1 = input('s1: ')
s2 = input('s2: ')
short_len = min(len(s1), len(s2))
s3 = ''
for i in range(short_len):
    s3 += s1[i] + s2[i]
s3 += s1[short_len:] + s2[short_len:]
print('s3:', s3)
""", "abc\nuvwxyz\n")
final += prob(3, "列出字串中任意三個字元的排列，並算總數", """
s = input('input a string: ')
count = 0
for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):
            if i == j or j == k or i == k:
                continue
            print(s[i] + s[j] + s[k], end=' ')
            count += 1
print()
print('The total number of permutations is', count)
""", "abcd\n")
final += prob(4, "數母音個數", """
s = input('s: ').lower()
count = 0
for c in s:
    if c in 'aeiou':
        count += 1
print(count)
""", "statements\n")
final += prob(5, "用 find() 找出所有 t 的位置", """
s = "if the user doesn't provide one of these, a default is assumed"
i = s.find('t')
while i != -1:
    print(i, end=' ')
    i = s.find('t', i + 1)
print()
""")
final += prob(6, "判斷字串是 alphabetic、decimal 還是 hexadecimal", """
import string
s = input('s: ').strip()
if s.isalpha():
    print('alphabetic')
elif s.isdecimal():
    print('decimal')
else:
    is_hex = len(s) > 0
    for c in s:
        if c not in string.hexdigits:
            is_hex = False
    if is_hex:
        print('hexadecimal')
    else:
        print('none')
""", "1aF9\n", note="順序很重要：`'123'` 同時是 decimal 也是 hexadecimal，所以先判斷 decimal")
final += prob(7, "輸出句子的第二個單字", """
sentence = input('sentence: ')
words = sentence.split()
if len(words) >= 2:
    print('The second word is', words[1])
else:
    print('There is no second word.')
""", "This is a possible value of sentence.\n")
final += prob(8, "判斷迴文（忽略大小寫、標點、空白）", """
import string
s = input('Input a string: ').lower()
bad_chars = string.whitespace + string.punctuation
for char in bad_chars:
    s = s.replace(char, '')
if s == s[::-1]:
    print('it is a palindrome')
else:
    print('it is NOT a palindrome')
""", "Madam I'm Adam\n")
final += prob(9, "最後一個單字的長度（標點不算字母）", """
import string
s = input('s: ')
for p in string.punctuation:
    s = s.replace(p, ' ')     # 標點換成空白，當作分隔
words = s.split()
if len(words) > 0:
    print(len(words[-1]))
else:
    print(0)
""", "Hi last.word!!\n", note="講義的 `Hi last-word!!` 答案是 9，代表 `-` 要算在單字裡；如果要符合，就把 `-` 從要換掉的標點中拿掉")
final += prob(10, "檢查是不是合法的元智 IP（140.138.xxx.xxx，xxx 是 0～255）", """
ip = input('IP: ').strip()
parts = ip.split('.')
valid = len(parts) == 4
if valid:
    for p in parts:
        if not p.isdigit() or int(p) > 255:
            valid = False
if valid and (parts[0] != '140' or parts[1] != '138'):
    valid = False
if valid:
    print('Valid YZU IP')
else:
    print('Invalid YZU IP')
""", "140.138.100.300\n")
final += prob(11, "逗號分隔的 4 位二進位數，找出能被 5 整除的", """
s = input('Input: ')
result = []
for b in s.split(','):
    if int(b, 2) % 5 == 0:
        result.append(b)
print(','.join(result))
""", "0100,0011,1010,1001,1111\n")
final += prob(12, "單字順序反轉 / 每個單字自己反轉", """
s = input('s: ')
words = s.split()
print(' '.join(words[::-1]))      # 單字順序反轉
rev_words = []
for w in words:
    rev_words.append(w[::-1])
print(' '.join(rev_words))        # 每個單字自己反轉
""", "Today is hot\n")
final += prob(13, "只反轉字母，其他字元留在原位", """
s = input('S: ')
chars = list(s)        # ★ 字串不能改，先轉成 list（第 7 章）
i, j = 0, len(chars) - 1
while i < j:
    if not chars[i].isalpha():
        i += 1
    elif not chars[j].isalpha():
        j -= 1
    else:
        chars[i], chars[j] = chars[j], chars[i]
        i += 1
        j -= 1
print(''.join(chars))
""", "a-bC-dEf-ghIj\n")
apply('/mnt/project-files/notes/ch03_04_演算法與字串.md', ins, '練習題', final)
print('ok')
