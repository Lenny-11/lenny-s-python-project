import random

# how many random numbers you want
count = 3

for i in range(count):
    num = random.randint(1, 100)  # random number between 1 and 100
    print("Number:", num)
if num==0:
    print("this number is neutral")
    if num % 2 == 0:
        print("This number is Even\n")
    else:
        print("This number is Odd\n")