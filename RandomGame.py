from random import randint
roll=randint(1,100)
tries=0
num=0
while num!=roll:
    num=int(input("Guess (1-100):"))
    tries=tries+1

    if num>roll:
        print("TO High!")
    elif num<roll:
        print("Too Low!")
    else:
        print(f"Correct! You Got It In {tries} tries.")
        
    

