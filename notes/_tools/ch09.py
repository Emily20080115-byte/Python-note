import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
G = 'Four score and seven years ago our fathers brought forth on this continent,\na new nation, conceived in Liberty, and dedicated to the proposition\nthat all men are created equal. Now we are engaged in a great civil war,\ntesting whether that nation, or any nation so conceived and so dedicated,\ncan long endure.\n'
ins = [
("## 三、用迴圈走過字典", ex("建立、新增、修改、查詢", """
stock = {'apple': 5, 'banana': 3}
stock['kiwi'] = 10          # 新增
stock['apple'] = 8          # 修改
print(stock)
print(stock['banana'], len(stock))
print('kiwi' in stock, 8 in stock)     # in 判斷的是 key
print(stock.get('grape', 0))           # 沒有這個 key → 回傳 0
""")),
("## 四、字典的方法", ex("走過字典，印出總價", """
price = {'apple': 30, 'banana': 15, 'kiwi': 20}
qty = {'apple': 2, 'banana': 6, 'kiwi': 1}
total = 0
for fruit, p in price.items():
    cost = p * qty[fruit]
    print(f'{fruit:<8}{p:>4} x {qty[fruit]} = {cost}')
    total += cost
print('total:', total)
""")),
("## 五、☞ 統計出現次數", ex("pop 和 del", """
d = {'a': 1, 'b': 2, 'c': 3}
x = d.pop('a')
print(x, d)
del d['b']
print(d)
""")),
("## 六、字典排序", ex("數一數每個字母出現幾次", """
s = 'mississippi'
count = {}
for c in s:
    if c in count:
        count[c] += 1
    else:
        count[c] = 1
print(count)

from collections import Counter
c = Counter(s)
print(c.most_common(2))
""")),
("## 七、字典生成式", ex("照次數由多到少排", """
count = {'m': 1, 'i': 4, 's': 4, 'p': 2}
for k, v in sorted(count.items(), key=lambda x: x[1], reverse=True):
    print(k, v)
""")),
("## 八、函式呼叫", ex("字典生成式", """
words = ['apple', 'kiwi', 'banana']
lengths = {w: len(w) for w in words}
print(lengths)
long_words = {w: n for w, n in lengths.items() if n > 4}
print(long_words)
""")),
("---\n\n# Part 2", ex("* 和 ** 打包、拆開", """
def total(*nums):          # 參數個數不固定
    s = 0
    for n in nums:
        s += n
    return s

print(total(1, 2), total(1, 2, 3, 4))
lst = [5, 6, 7]
print(total(*lst))         # 把 list 拆開傳進去

def intro(name, age):
    print(name, 'is', age)

info = {'name': 'Amy', 'age': 18}
intro(**info)
""")),
("## 二、集合運算", ex("用 set 去掉重複", """
lst = [3, 1, 3, 2, 1, 3]
s = set(lst)
print(s, len(s))
print(sorted(s))
print(set('hello'))
""")),
("## 三、集合的方法", ex("兩個社團的成員", """
music = {'Amy', 'Bob', 'Cindy', 'Dan'}
art = {'Cindy', 'Dan', 'Eve'}
print('both:', sorted(music & art))
print('any:', sorted(music | art))
print('music only:', sorted(music - art))
print('only one club:', sorted(music ^ art))
""")),
("## 四、集合生成式", ex("add、remove、discard", """
s = {1, 2}
s.add(3)
s.add(2)          # 已經有，不變
print(s)
s.discard(10)     # 沒有也不會錯
s.remove(1)
print(s)
""")),
("---\n\n## 練習題", ex("集合生成式：找出句子裡用到的母音", """
s = 'programming is fun'
print(sorted({c for c in s if c in 'aeiou'}))
""")),
]
final = "## 章末練習（講義的練習題，附完整程式碼）\n\n> 先自己試著寫，寫不出來再看答案。\n"
final += prob(1, "人口密度表（用 f-string 對齊）", """
population_dict = {'California': 38332521, 'Texas': 26448193, 'New York': 19651127,
                   'Florida': 19552860, 'Illinois': 12882135}
area_dict = {'California': 423967, 'Texas': 695662, 'New York': 141297,
             'Florida': 170312, 'Illinois': 149995}
print(f"{'state':<12}{'population':>12}{'area':>10}{'density':>10}")
for state in population_dict:
    pop = population_dict[state]
    area = area_dict[state]
    print(f'{state:<12}{pop:>12}{area:>10}{pop / area:>10.3f}')
""")
final += prob(2, "刪掉 lst 裡有的 key，找不到的放進 not_found", """
d = {1: 2, 3: 4, 5: 6, 7: 8}
lst = [1, 6, 7]
not_found = []
for x in lst:
    if x in d:
        del d[x]
    else:
        not_found.append(x)
print(d)
print(not_found)
""")
final += prob(3, "整數轉羅馬數字", """
def to_roman(num):
    roman_mapping = {1000: 'M', 900: 'CM', 500: 'D', 400: 'CD', 100: 'C', 90: 'XC',
                     50: 'L', 40: 'XL', 10: 'X', 9: 'IX', 5: 'V', 4: 'IV', 1: 'I'}
    result = ''
    for value, symbol in roman_mapping.items():
        while num >= value:
            result += symbol
            num -= value
    return result

for n in [39, 246, 1776, 1954, 2014]:
    print(n, to_roman(n))
""")
final += prob(4, "羅馬數字轉整數（從右往左讀）", """
def roman_to_int(s):
    roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    num = 0
    pre = 0
    for ch in s[::-1]:
        n = roman[ch]
        if n >= pre:
            num += n
            pre = n
        else:            # 比右邊的小 → 減（例如 IV 的 I）
            num -= n
    return num

for s in ['MCMLIV', 'MCMXC', 'MMXIV']:
    print(s, roman_to_int(s))
""")
final += prob(5, "統計檔案中每個單字出現次數（忽略大小寫、去標點），照字母排序", """
import string
count = {}
with open('gettysburg.txt') as f:
    for line in f:
        for word in line.split():
            word = word.lower().strip(string.punctuation + string.whitespace)
            if word != '':
                count[word] = count.get(word, 0) + 1
for word in sorted(count)[:8]:          # 只印前 8 個示範
    print(word, count[word])
print('Total', len(count))
""", files={'gettysburg.txt': G}, note="資料檔只放了演講的前幾句；講義的完整檔案 Total 是 138")
final += prob(6, "找出前五個最常出現的單字（Counter）", """
import string
from collections import Counter
words = []
with open('gettysburg.txt') as f:
    for line in f:
        for word in line.split():
            word = word.lower().strip(string.punctuation)
            if word != '':
                words.append(word)
for word, n in Counter(words).most_common(5):
    print(word, n)
""", files={'gettysburg.txt': G})
final += prob(7, "字串中出現最多次的字元（一樣多就取先出現的）", """
s = input('Input: ')
count = {}
for c in s:
    count[c] = count.get(c, 0) + 1
best = s[0]
for c in s:                     # 照字串順序找，先出現的優先
    if count[c] > count[best]:
        best = c
print(best, count[best])
""", "programming\n")
final += prob(8, "產生 {1: 1, 2: 4, …, 20: 400} 的字典", """
def make_squares():
    return {n: n ** 2 for n in range(1, 21)}

def main():
    d = make_squares()
    print(d)

main()
""")
final += prob(9, "Two Sum（用字典，一次走完）", """
def two_sum(nums, target):
    seen = {}                       # {數字: index}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
""")
final += prob(10, "每一天 Close 的平均（字典：日期 → 價格 list）", """
prices = {}
with open('prices.txt') as f:
    f.readline()                       # 跳過標題
    for line in f:
        try:
            date, time, close = line.split()
            close = float(close)
        except ValueError:
            continue                   # 壞資料跳過
        if date not in prices:
            prices[date] = []
        prices[date].append(close)
print('Date', 'avg_close')
for date in sorted(prices):
    lst = prices[date]
    print(date, f'{sum(lst) / len(lst):.3f}')
""", files={'prices.txt': 'Date Time Close\n2008/01/02 09:30 94.49\n2008/01/02 10:30 94.93\n2008/01/02 11:30 9x.75\n2008/01/03 09:30 96.22\n2008/01/03 10:30 99.33\n'})
final += prob(11, "has_dups：用 Counter 和 set 兩種寫法", """
from collections import Counter

def has_dups_counter(lst):
    return Counter(lst).most_common(1)[0][1] > 1

def has_dups_set(lst):
    return len(lst) != len(set(lst))

for lst in [[1, 2, 3, 2], [1, 2, 3, 4]]:
    print(has_dups_counter(lst), has_dups_set(lst))
""")
final += prob(12, "兩個句子中「不共同」的單字", """
from collections import Counter

def uncommon_from_sentences(A, B):
    count = Counter(A.split() + B.split())
    return [k for k, v in count.items() if v == 1]

print(uncommon_from_sentences('this apple is sweet', 'this apple is sour'))
print(uncommon_from_sentences('apple apple', 'banana'))
""")
final += prob(13, "去掉重複，由大到小排序", """
def remove_dup(lst):
    return sorted(set(lst), reverse=True)

print(remove_dup([1, 2, 2, 3, 1, 4]))
""")
final += prob(14, "只出現在其中一個 list 的元素（不重複、排序）", """
def only_one_side(lst1, lst2):
    return sorted(set(lst1) ^ set(lst2))

print(only_one_side([4, 3, 2, 6, 2], [1, 2, 4, 1, 5]))
""")
final += prob(15, "每個數字出現的次數是不是都不一樣", """
from collections import Counter

def unique_occurrences(arr):
    cnt = Counter(arr)
    return len(cnt) == len(set(cnt.values()))

print(unique_occurrences([1, 2, 2, 1, 1, 3]))
print(unique_occurrences([1, 2]))
print(unique_occurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]))
""")
apply('/mnt/project-files/notes/ch09_字典與集合.md', ins, '練習題', final)
print('ok')
