import sys; sys.path.insert(0,'/tmp/nb')
from nblib import *
def img(f, cap): return f"\n![{cap}](img/ch00/{f})\n*圖：{cap}*\n"
md = """# Ch0　電腦科學入門（The Study of Computer Science）

> 記號說明：⚠ = 常見錯誤　★ = 我自己的補充（講義沒寫）　☞ = 老師強調
> 圖：標「取自講義」的是原 PDF 的圖，其他是照著好抄的方式重畫的
> 程式碼都用 Jupyter Notebook 的樣子呈現：`[n]:` 是格子編號，下面是執行結果

---

## 一、電腦 = 硬體 + 軟體

- **硬體**（Hardware）：摸得到的東西，CPU、記憶體、硬碟、螢幕、鍵盤…
- **軟體**（Software）：程式
  - **作業系統**（OS）：Windows、macOS、Linux、Android、iOS
  - **應用程式**（App）：瀏覽器、LINE、遊戲、Python…
- 一層一層溝通：**使用者 → 應用程式 → 作業系統 → 硬體**（箭頭 = 資訊流動的方向）
- 使用者只跟應用程式互動，應用程式再透過 OS 去叫硬體做事
""" + img('slide_layers.png','電腦的分層：User → App → OS → Hardware（取自講義）') + """
---

## 二、主要硬體

| 硬體 | 做什麼 | 重點 |
|---|---|---|
| **CPU**（中央處理器） | 電腦的**大腦**，控制裝置、執行指令 | 裡面有運算邏輯單元（ALU）、控制單元（CU）、暫存器 |
| **RAM**（主記憶體） | 放**正在執行**的程式指令和資料 | ⚠ 要電力維持，**關機就消失** |
| **硬碟**（HD／SSD） | 長期存放檔案和程式 | 關機也還在，但比 RAM 慢 |
| **主機板** | 把所有零件接在一起 | 硬碟接 SATA（舊的是 IDE） |
| **輸入／輸出** | 鍵盤、滑鼠、螢幕、印表機 | I/O subsystem |

- CPU 和 RAM 之間靠**匯流排**（bus）傳東西：
  - **Data bus**（資料匯流排）：傳資料本身
  - **Address bus**（位址匯流排）：告訴 RAM 要哪一格
  - **Control bus**（控制匯流排）：告訴 RAM 要讀還是寫
- RAM 全名 Random Access Memory，☞ 老師說：**愈大愈好，現在至少 16GB 或 32GB 以上，64GB 也不嫌多**

### CPU 執行循環：Fetch → Decode → Execute → Store

1. **Fetch**（取指令）：從記憶體拿下一個指令
2. **Decode**（解碼）：看懂指令要做什麼、需要哪些參數
3. **Execute**（執行）：真的去算（ALU 負責運算）
4. **Store**（存結果）：把結果寫回記憶體
5. **Repeat**：一直重複（很簡單，但非常快）

- ★ 第 1 章筆記也有這個循環的圖，可以對照看

---

## 三、什麼是程式（Program）

- **程式**：一序列的**指令**，告訴 CPU 依照特定順序做事
- **高階語言**（High-level）：比較像英文，人看得懂 → **Python**、C/C++、Java
- **低階語言**（Low-level）：組合語言（Assembly）、機器語言（全部都是 0 和 1）
- 高階語言要先**翻譯**成機器語言，CPU 才看得懂
""" + img('slide_langs.png','同一段程式：高階語言 → 組合語言 → 機器語言（取自講義）') + """
- ★ 同一件事，Python 寫一行，組合語言要好幾行，機器語言就是一大堆 0 和 1

---

## 四、Program、Process、Thread

| | Program（程式） | Process（程序、進程） | Thread（執行緒、線程） |
|---|---|---|---|
| 是什麼 | 一個**檔案**，存在硬碟／隨身碟 | **正在執行**的程式 | process 裡**最小的執行單位** |
| 死的活的 | **死的** | **活的** | 活的 |
| 佔 RAM 嗎 | ✗ 不佔，CPU 也不執行 | ✓ 佔用 RAM，CPU 會執行 | 共用 process 的記憶體 |
| 數量 | 一個檔案 | 同一個 program 可以開**很多份** process | 一個 process 可以有**多個** thread |

- 一個 process 有多個 thread → 叫 **multi-threaded process**
- 每個 thread 有**自己要做的工作**、**自己的執行路徑**（自己的 register 和 stack），但共用 code、data、files
- ☞ multi-threaded 的程式要由**程式設計師自己設計**，不是自動的
- ★ 生活例子：Chrome 是一個 program；開三個 Chrome 視窗 → 可能是好幾個 process；一個分頁裡同時下載和播影片 → 多個 thread
""" + img('ppt.png','Program、Process、Thread 的關係（★ 自己畫的）') + img('slide_threads.png','單執行緒 vs 多執行緒（取自講義）') + """
---

## 五、二進位（Binary）

- 電腦裡**所有東西本質上都是二進位**：數字（整數、浮點數）、文字、聲音、圖片、影片，都是 0 和 1 編碼出來的
- 1 個 **bit** 只有兩種狀態：**0、1**
- 多個 bit 組合可以表示更多：**n 個 bit → 2ⁿ 種狀態**（4-bit → 16 種）
- **十進位**：每一位是 10 的次方 → 735₁₀ = 7×10² + 3×10¹ + 5×10⁰
- **二進位**：每一位是 2 的次方 → 101₂ = 1×2² + 0×2¹ + 1×2⁰ = 5

| 位置 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| 代表 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

- 例：10011011₂ = 128 + 16 + 8 + 2 + 1 = **155**
""" + ex("★ 用 Python 檢查二進位（bin、int(…, 2)、0b 開頭）", """
bin(155)           # 十進位 → 二進位字串
int('10011011', 2) # 二進位字串 → 十進位
0b101              # 0b 開頭 = 直接寫二進位數字
2 ** 4             # 4 個 bit 可以表示幾種狀態
""", split=True) + """
- ⚠ `bin()` 回傳的是**字串**，前面有 `'0b'`

---

## 六、十六進位（Hexadecimal）

- 用 **0～9 和 A～F**（A=10、B=11 … F=15），每一位是 **16 的次方**
- ☞ **4 個 bit 剛好 = 1 個十六進位數字**（0000 = 0 … 1111 = F），所以常用來縮寫二進位
- 例：(2C9B)₁₆ = 2×16³ + 12×16² + 9×16¹ + 11×16⁰ = 8192 + 3072 + 144 + 11 = **11419**
""" + img('slide_hex.png','十六進位對照表與轉換（取自講義）') + ex("★ 用 Python 檢查十六進位", """
int('2c9b', 16)    # 十六進位 → 十進位
hex(11419)         # 十進位 → 十六進位字串
0xFF               # 0x 開頭 = 直接寫十六進位
""", split=True) + """
---

## 七、浮點數（Floating point）

- **單精度**（single）：32 bits = 正負號 1 + 指數 8 + 小數 23
- **雙精度**（double）：64 bits = 正負號 1 + 指數 11 + 小數 52（☞ Python 的 float 是這種）
- 公式：x = (−1)ˢ × (1 + Fraction) × 2^(Exponent − Bias)
- ☞ 因為 fraction 的**容量有限**，浮點數是一個**近似值** → 所以 `0.1 + 0.2` 不會剛好等於 `0.3`
""" + img('slide_float.png','浮點數的格式（取自講義）') + """
- 講義的題目：`0001 0001 0100 1000 0000 0000 0000 0000`（單精度）存的是多少？答案 **1.5777218E-28**
""" + ex("★ 用 Python 驗證講義的答案，再看看浮點數誤差", """
import struct
bits = '0001 0001 0100 1000 0000 0000 0000 0000'.replace(' ', '')
n = int(bits, 2)                              # 先當成整數
x = struct.unpack('>f', n.to_bytes(4, 'big'))[0]   # 再當成單精度浮點數解讀
print(x)
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
""") + """
- ★ `struct` 這段不用背，只是證明講義答案是對的；重點是**浮點數有誤差**（第 2 章也會再提）

---

## 八、文字編碼：ASCII 和 Unicode

- **ASCII**（American Standard Code for Information Interchange）：用數字代表英文字母和符號
  - 早期 **7 bits → 128 個字元**，後來擴展成 **8 bits → 256 個**（0～255）
  - ⚠ 只能表示英文和歐洲字母，**沒辦法表示中日韓文**
- **Unicode**（統一碼、萬國碼）：全世界的文字都能編碼，**ASCII 是 Unicode 的子集合**
  - 最常見的格式：**UTF-8**（和 ASCII 相容）、UTF-16
- ☞ 老師在表上圈的：**字元 '0' 代表數字 48**（數字 0 和字元 '0' 不一樣！）
- ASCII **10 = Line Feed**（換行）、**13 = Carriage Return**（回到行首）；Windows 按 Enter 會產生這兩個字元
""" + img('slide_ascii.png','ASCII 對照表（取自講義）') + ex("★ ord() 查編號、chr() 用編號找字元", """
ord('0')           # 字元 '0' 的編號
ord('A')
ord('a')
chr(65)
ord('中')          # 中文在 Unicode 裡的編號（超過 255）
'中'.encode('utf-8')   # UTF-8 用 3 個 byte 存一個中文字
""", split=True) + """
- 好記：**'0' = 48、'A' = 65、'a' = 97**，大小寫差 32
- ★ `ord`、`chr` 第 3～4 章字串會再用到

---

## 九、記憶體單位

| 單位 | 大小 |
|---|---|
| **bit** | 1 個二進位數字（0 或 1） |
| **Byte** | **8 bits**，例如 10110010 |
| 1 KB（kilobyte） | 2¹⁰ bytes = **1024** bytes |
| 1 MB（megabyte） | 2²⁰ bytes = 1024 KB |
| 1 GB（gigabyte） | 2³⁰ bytes = 1024 MB |
| 1 TB（terabyte） | 2⁴⁰ bytes = 1024 GB |
| 1 PB（petabyte） | 2⁵⁰ bytes = 1024 TB |
| 1 EB（exabyte） | 2⁶⁰ bytes = 1024 PB |

- 口訣：**K → M → G → T → P → E**，每一級 ×1024
- ⚠ 小寫 b = bit、大寫 B = Byte，差 8 倍（網速 100 Mbps 是 bit）
""" + ex("★ 16GB 的 RAM 到底是幾個 byte？", """
2 ** 10            # 1 KB
16 * 2 ** 30       # 16 GB 換成 byte
""", split=True) + """
---

## 十、章末小練習（★ 自己出的，附程式碼）

### 練習 1　十進位轉二進位（不用 bin，自己一直除以 2）

""" + cells("""
n = int(input('n: '))
result = ''
x = n
while x > 0:
    result = str(x % 2) + result   # 餘數放到最前面
    x = x // 2
print(n, '的二進位是', result)
print('用 bin 檢查：', bin(n))
""", ['155']) + """
- 方法：**一直除以 2，餘數由下往上讀**

### 練習 2　二進位轉十進位（自己乘 2 的次方）

""" + cells("""
b = input('binary: ')
total = 0
power = 0
for ch in reversed(b):          # 從最右邊（2 的 0 次方）開始
    total += int(ch) * 2 ** power
    power += 1
print(total)
print('用 int 檢查：', int(b, 2))
""", ['10011011']) + """
### 練習 3　輸入檔案大小（byte），換成最適合的單位

""" + cells("""
size = int(input('bytes: '))
units = ['B', 'KB', 'MB', 'GB', 'TB']
i = 0
x = size
while x >= 1024 and i < len(units) - 1:
    x = x / 1024
    i += 1
print(f'{size} bytes = {x:.2f} {units[i]}')
""", ['17179869184']) + """
### 練習 4　n 個 bit 可以表示幾種狀態？

""" + cells("""
for n in [1, 4, 8, 16, 32]:
    print(f'{n:2d} bits → {2 ** n} 種')
""") + "\n- 8 bits = 256 種 → 剛好就是擴展後的 ASCII（0～255）\n"
open('/mnt/project-files/notes/ch00_電腦科學入門.md','w').write(md)
