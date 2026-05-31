# Lesson 01 - Step 4: while 迴圈 + random 模組
# 學習重點：while、迴圈控制、import、random

# === while 迴圈：條件為真就一直跑 ===
# 結構：
# while 條件:
#     要重複做的事

count = 1
while count <= 3:
    print(f"第 {count} 次")
    count = count + 1      # 也可以寫 count += 1（簡寫，效果一樣）
# 跳出迴圈後 count = 4

# === 危險：忘了更新條件 → 無窮迴圈 ===
# while True:
#     print("我會印不停")   # 千萬別這樣跑，會卡死

# === break：直接跳出迴圈 ===
n = 0
while True:                # 條件永遠為真
    n += 1
    if n == 5:
        break              # 碰到就跳出
    print(f"n = {n}")
print("跳出迴圈了")

# === import：載入別人寫好的模組 ===
# random 是 Python 內建模組，提供隨機相關功能
import random

# random.randint(a, b)：產生 a~b 之間的整數（兩端都包含）
secret = random.randint(1, 100)
print(f"電腦想了一個數字（偷看用）：{secret}")

# === 組合：讓使用者一直猜，猜對才停 ===
print("\n=== 猜數字小遊戲 (雛形) ===")
while True:
    guess = int(input("猜 1~100："))
    if guess == secret:
        print("猜對了！")
        break
    elif guess < secret:
        print("太小")
    else:
        print("太大")
