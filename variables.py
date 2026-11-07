# # In Python, variables are used to store data that can be used and manipulated throughout a program. A variable is created the moment you assign a value to it using the assignment operator (=).

# age = 34 # integer
# name = "Harry" # string
# cgpa = 4.55 # float

# # Rule of defining a variable in Python  
# # Variable names must start with a letter (a-z, A-Z) or an underscore (_).
# # They can contain letters, numbers, and underscores.
# # Variable names are case-sensitive (age and Age are different).
# # Avoid using Python keywords (e.g., if, for, while) as variable names.

# # 34age = 4 # Invalid because variable cannot start with a number
# age = 32 # Valid because variable can start with a number 
# # a$$ge = 45 # Invlaid because variables cannot contain special characters other than _
# __age = 34
# __nice_45 = 34
# a_b_c_7 = "Sam"

#Swap Two Numbers:

a=22
b=33.40
print("Before Swapping: a=" ,a, "b=",b)
a,b=b,a
print("After Swapping:a=" ,a, "b=" ,b)



#Area of a circle. pie* r^2
r=5
pie=3.14
area=pie*r**2
print("Area Of a circle:", area)

#Simple Interest Calculator

principle= 20000
time=24
rate=2
interest=(principle*rate*time)/100
print("Simple Intrest id:", interest)

# Tempreature Coversion
celsius = float(input("Enter Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("In Fahrenheit:", fahrenheit)

#Are of rectengle
length=90
width=30
are= length*width
print("Area of Rectengle:", area)

