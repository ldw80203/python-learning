height = float(input("請輸入身高(公分)"))
weight = float(input("請輸入體重(公斤)"))
bmi = weight/ (height/100)**2
print(f"BMI={bmi:.2f}")
if bmi<18.5:
    print("過輕")
elif 18.5<=bmi and bmi<=24:
    print("正常")
elif 24<bmi and bmi<=27:
    print("過重")
else:
    print("肥胖")
   