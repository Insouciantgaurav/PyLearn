# What is Typecasting?
# Typecasting is the process of converting one data type to another.
# Python provides built-in functions for typecasting:
# int(): Converts to integer.
# float(): Converts to float.
# str(): Converts to string.
# bool(): Converts to boolean.

a=45
print(type(a))

b=345.98
print(type(b))

c="Hello"
print(type(c))

d=True
print(type(d))

e=1,2,3,4,5
print(type(e))

f=[1,2,3,4,5]
print(type(f))

intToFlot=float(a)
print(intToFlot)
print(type(intToFlot))

# stringToInt=int(c) # This will raise an error because "Hello" cannot be converted to an integer.
# print(stringToInt)
# print(type(stringToInt))

intToString=str(a)
print(intToString)
print(type(intToString))

tupleTOList=list(e)
print(tupleTOList)
print(type(tupleTOList))

listToTuple=tuple(f)
print(listToTuple)
print(type(listToTuple))
