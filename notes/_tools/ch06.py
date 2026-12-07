import sys; sys.path.insert(0,'/tmp/ex')
from lib import *
A = 'Hello\nWelcome\nHow is today...\n'
ins = [
("## 七、讀檔", ex("寫檔再讀回來：'w' 和 'a' 的差別", """
f = open('note.txt', 'w')
f.write('first\\n')
f.close()

f = open('note.txt', 'w')      # w → 先清空
f.write('second\\n')
f.close()

f = open('note.txt', 'a')      # a → 接在後面
f.write('third\\n')
f.close()

f = open('note.txt', 'r')
print(f.read())
f.close()
""")),
("### with 寫法", ex("三種讀法比較（a.txt 有三行：Hello / Welcome / How is today...）", """
f = open('a.txt')
print(repr(f.read()))
f.close()

f = open('a.txt')
print(repr(f.readline()))
print(repr(f.readline()))      # 接著讀下一行
f.close()

f = open('a.txt')
print(f.readlines())
f.close()
""", files={'a.txt': A})),
("### 編碼 encoding", ex("用 with 幫每一行加上行號，寫進新檔", """
with open('a.txt') as fin, open('a_num.txt', 'w') as fout:
    num = 1
    for line in fin:
        print(f'{num}: {line.strip()}', file=fout)
        num += 1

with open('a_num.txt') as f:
    print(f.read())
""", files={'a.txt': A})),
("---\n\n# Part 2", ex("讀 CSV，算某一欄的平均（scores.csv）", """
import csv
total = 0
count = 0
with open('scores.csv', newline='') as f:
    reader = csv.reader(f)
    header = next(reader)          # ★ next() 拿第一列（標題）跳過
    for row in reader:
        total += int(row[1])
        count += 1
print(header)
print('average:', total / count)
""", files={'scores.csv': 'name,score\nAmy,90\nBob,75\nCindy,84\n'})),
("## 二、try / except", ex("看看各種錯誤的名稱", """
tests = ['int("abc")', '10 / 0', '[1, 2][5]', '"1" + 2', 'open("nofile.txt")']
for t in tests:
    try:
        eval(t)            # ★ eval 把字串當程式執行，這裡只是為了示範
    except Exception as e:
        print(f'{t:<20} {type(e).__name__}')
""")),
("### ☞ 老師的建議", ex("一直輸入到是整數為止", """
while True:
    try:
        n = int(input('Enter an integer: '))
        break
    except ValueError:
        print('Not an integer, try again.')
print('You entered', n)
""", "abc\n3.5\n42\n") + ex("else 和 finally 什麼時候會執行", """
for s in ['10', 'x']:
    try:
        n = int(s)
    except ValueError:
        print(s, '-> except')
    else:
        print(s, '-> else')
    finally:
        print(s, '-> finally')
""")),
]
final = "## 章末練習（講義的練習題，附完整程式碼）\n\n> 練習用的資料檔要自己用記事本建立，☞ 存檔時注意副檔名。\n"
final += prob("6-0", "反轉檔案的每一行（講義 Code Listing 6.1）", """
input_file = open('input.txt', 'r')
output_file = open('output.txt', 'w')
for line_str in input_file:
    line_str = line_str.strip()
    new_str = line_str[::-1]
    print(new_str, file=output_file)
input_file.close()
output_file.close()

with open('output.txt') as f:      # 印出來檢查
    print(f.read())
""", files={'input.txt': 'First Line\nSecond Line\nThird Line\n'})
final += prob("6-1", "讀 numbers.txt 的數字，算平均", """
total = 0
count = 0
with open('numbers.txt', 'r') as f:
    for line in f:
        line = line.strip()
        if line == '':           # 跳過空行
            continue
        total += int(line)
        count += 1
print('average:', total / count)
""", files={'numbers.txt': '100\n90\n80\n50\n'})
final += prob("6-2", "先輸入筆數，再輸入 name、score，寫進 golf.txt", """
n = int(input('How many players? '))
with open('golf.txt', 'w') as f:
    for i in range(n):
        name = input('name: ')
        score = input('score: ')
        print(name, file=f)
        print(score, file=f)

with open('golf.txt') as f:
    print(f.read())
""", "3\nEmily\n30\nMike\n20\nJonathan\n23\n")
final += prob("6-3", "把 golf.txt 改成 Name:／Score: 格式，寫進 golf2.txt", """
with open('golf.txt') as fin, open('golf2.txt', 'w') as fout:
    while True:
        name = fin.readline()
        if name == '':           # 讀到檔案結尾 → 空字串
            break
        score = fin.readline()
        print('Name:', name.strip(), file=fout)
        print('Score:', score.strip(), file=fout)

with open('golf2.txt') as f:
    print(f.read())
""", files={'golf.txt': 'Emily\n30\nMike\n20\nJonathan\n23\n'})
final += prob(4, "找出母音 a、e、i、o、u 各出現一次且照順序的單字", """
def clean_word(word):
    return word.strip().lower()

def get_vowels_in_word(word):
    vowels_in_word = ''
    for char in word:
        if char in 'aeiou':
            vowels_in_word += char
    return vowels_in_word

with open('dictionary.txt') as data_file:
    for word in data_file:
        word = clean_word(word)
        if len(word) <= 6:
            continue
        if get_vowels_in_word(word) == 'aeiou':
            print(word)
""", files={'dictionary.txt': 'a\naardvark\nfacetious\nabstemious\nbanana\nAbstemiously\neducation\n'})
final += prob(5, "讀 numbers.txt 算平均，不能轉 int 的跳過，也要處理找不到檔案", """
def average_of_file(filename):
    total = 0
    count = 0
    try:
        with open(filename) as f:
            for line in f:
                try:
                    total += int(line.strip())
                    count += 1
                except ValueError:
                    print('skip:', line.strip())
        print('average:', total / count)
    except FileNotFoundError:
        print('The file', filename, "doesn't exist.")

average_of_file('numbers2.txt')
average_of_file('nofile.txt')
""", files={'numbers2.txt': '100\n90\n80x\n50\n'})
final += prob(6, "輸入檔名和行號，印出那一行（講義的例外處理範例）", """
file_str = input('Open what file: ')
find_line_str = input('Which line (integer): ')
try:
    input_file = open(file_str)
    find_line_int = int(find_line_str)
    line_count_int = 1
    for line_str in input_file:
        if line_count_int == find_line_int:
            print(f'Line {find_line_int} of file {file_str} is {line_str.strip()}')
            break
        line_count_int += 1
    else:
        print(f'Line {find_line_int} of file {file_str} not found')
    input_file.close()
except FileNotFoundError:
    print('The file', file_str, "doesn't exist.")
except ValueError:
    print('Line', find_line_str, "isn't a legal line number.")
print('End of the program')
""", "a.txt\n2\n", files={'a.txt': A})
final += prob(7, "讀股價檔，找 Close 欄的最大最小值，格式錯的資料跳過", """
max_close = None
min_close = None
with open('prices.txt') as f:
    f.readline()                       # 跳過標題列
    for line in f:
        try:
            date, time, close = line.split()
            close = float(close)
        except ValueError:             # 欄位數不對或不是數字
            print('bad data:', line.strip())
            continue
        if max_close is None or close > max_close:
            max_close = close
        if min_close is None or close < min_close:
            min_close = close
print('max:', max_close, 'min:', min_close)
""", files={'prices.txt': 'Date Time Close\n2008/01/02 09:30 94.49\n2008/01/02 10:30 94.93\n2008/01/02 11:30 9x.75\n2008/01/02 12:30\n2008/01/03 09:30 96.22\n2008/01/03 10:30 93.98\n'},
note="講義的資料檔是 `10co2008CO_err.txt`，這裡用自己做的小檔案示範；欄位分隔要看實際檔案是空白還是 tab")
apply('/mnt/project-files/notes/ch06_檔案與例外.md', ins, '練習題', final)
print('ok')
