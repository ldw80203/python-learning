# 挑戰：擲骰子模擬器
# 功能：
#   1. 每按 Enter 擲一次骰子（1~6）
#   2. 輸入 q 結束
#   3. 結束時印出總共擲了幾次
#
# 提示：
#   - import random
#   - random.randint(1, 6) 產生 1~6 的隨機整數
#   - 用 while True + break 控制
#   - input() 拿到的是字串，比較時要用 ""

# TODO 1: 載入 random 模組
import random

# TODO 2: 建立一個變數 count 計算擲了幾次
count = 0

# TODO 3: 用 while True 寫迴圈
while True:
    # TODO 4: 提示使用者「按 Enter 擲骰子，輸入 q 結束：」並接收輸入
    user_input = input("按 Enter 擲骰子，輸入 q 結束：")

    # TODO 5: 如果輸入是 "q"，就 break 跳出
    if user_input == 'q' :
        break

    # TODO 6: 擲骰子並印出結果，count 加 1
    result = random.randint(1,6)
    print(f"擲出了 {result}")
    if result == 6:
        print("恭喜骰到6點")
    count += 1

# TODO 7: 迴圈結束後，印出總共擲了幾次
print(f"總共擲了 {count} 次")
