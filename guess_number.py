# 專案：猜數字遊戲（完整版）
#
# 需求：
# 1. 電腦從 1~100 隨機選一個數字（玩家看不到）
# 2. 玩家最多有 7 次猜測機會
# 3. 每次玩家輸入數字後：
#    - 太大 → 提示「太大了」
#    - 太小 → 提示「太小了」
#    - 猜對 → 印出「猜對了！你用了 X 次」並結束
# 4. 7 次用完還沒猜中 → 印出「機會用完，答案是 X」並結束
# 5. 每次猜完都要顯示剩下幾次機會
# 6. 如果玩家輸入的不是數字（例如打字母），程式不能崩潰，要提示「請輸入數字」並讓他重猜
#    （這次的機會不算扣）
#
# 不准用：任何套件除了 random
import random
number = random.randint(1,100)
count = 0
left_times = 7
while left_times > 0:
    
    try :
        guess_number=int(input("請輸入數字:"))
    except ValueError:
        print("請輸入數字!")
        continue
    if guess_number > number:
        print("太大了")
        print(f"剩下{left_times}次機會")
    elif guess_number < number:
        print("太小了")
        print(f"剩下{left_times}次機會")
    else :
        print(f"猜對了!你用了{count}次")
        break
    count += 1
    left_times -= 1
else :
    print(f'機會用完，答案是{number}')
    