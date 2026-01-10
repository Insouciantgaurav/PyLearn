#Using the input() Function
#The input() function allows you to take user input from the keyboard.
#By default, input() returns a string. You can convert it to other data types as needed.

#a =int(input("ENter first Number"))
#b =int(input("Enter second number"))

#print (a+b)

# Output: 
# ENter first Number12
# Enter second number34
# 46


#x=float(input("Enter The number of your Choice"))
#y= float(input ("Enter Second number of your Choice"))
#print(x*y)

# Program 2: Multiple inputs
x, y,z= input("Enter three numbers separated by space: ").split()
x = int(x)
y = int(y)
z= int(z)
print("Sum =", x + y + z)