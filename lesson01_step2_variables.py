# Lesson 01 - Step 2: 變數、輸入、型別轉換
# 學習重點：變數、input()、型別 (str / int)、type()、int() 轉換

# === 變數 ===
# 變數就是「給資料取名字」，之後可以用名字來指代它
name = "ZONG"           # 字串 (string)
age = 25                # 整數 (integer)
height = 175.5          # 浮點數 (float)

print(name, age, height)

# === 印出時組合字串：f-string ===
# 在字串前加 f，{} 裡可以放變數，會自動代入
print(f"我叫 {name}，今年 {age} 歲")

# === type() 看型別 ===
print(type(name))    # <class 'str'>
print(type(age))     # <class 'int'>
print(type(height))  # <class 'float'>

# === input() 取得使用者輸入 ===
# 注意：input() 拿到的「永遠是字串」，就算使用者打數字也是字串
user_input = input("請輸入第一個數字：")
print(f"你輸入的是：{user_input}")
print(f"它的型別是：{type(user_input)}")  # 會看到 <class 'str'>
user_input2 = input("請輸入第二個數字:")
print(f"你輸入的是:{user_input2}")
print(f'它的型別是:{type(user_input2)}')
# === 型別轉換：int() / float() / str() ===
number = int(user_input)   # 把字串轉成整數
number2 = int(user_input2)
print(f"兩者和= {number + number2}")
