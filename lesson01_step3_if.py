# Lesson 01 - Step 3: 條件判斷 if / elif / else
# 學習重點：比較運算子、if 結構、縮排 (indent)

# === 比較運算子 ===
# >   大於        <   小於
# >=  大於等於    <=  小於等於
# ==  等於 (注意是兩個等號，一個 = 是「賦值」)
# !=  不等於

# === if 基本結構 ===
# 注意：Python 用「縮排」表示哪些程式屬於 if 區塊
# 縮排通常用 4 個空格，整個區塊要對齊

answer = 50
guess = int(input("猜一個數字 (0~100)："))

if guess > answer:
    print("太大了")
elif guess < answer:        # elif = else if，可以有多個
    print("太小了")
else:                       # 以上條件都不成立才會跑這裡
    print("猜對了！")

# === 也可以組合條件：and / or / not ===
score = int(input("輸入分數："))

if score >= 90:
    print("優等")
elif score >= 60 and score < 90:   # 同時滿足兩個條件
    print("及格")
else:
    print("不及格")
