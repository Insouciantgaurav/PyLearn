weight=float(input("Enter Your Weight:"))
height=float(input("Enter Your Height"))
bmi=weight/height **2

print("Your BMI is:",bmi)

if (bmi<18.5):
    print("You are Underweight")
elif(bmi>=18.5 and bmi<24.9):
    print("You are Normal Weight")
else:
    print("You are Overweight")





