"""Ask how many subjects there are, and store the answer as a whole number.
Before the loop, create a "total" variable that starts at 0.
Repeat once per subject:
Ask for that subject's mark, as a number.
Add the mark to the total.
After the loop ends, work out the average: the total divided by the number of subjects.
Print the total and the average."""



Sub=int(input("Enter the Number of Subjects"))
Total=0
for i in range(1,(Sub+1)):
    num=float(input(f"Enter Marks of {i}:"))
    Total=Total+num
print("The Average of All Marks:",Total/Sub)




