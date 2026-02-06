#Functions are also called methods
from os.path import defpath

from assignment import count

#1. Standard library function or inbuilt functions-Already existent

y = max(56, 67, 345, 213, 5666,  676,5643565,)

print(y)

x=min(55766,7568,54532,5435,45,4,31,6,345,4,52,1,56,4,5,6,4,3)
print(x)

#2.User-defined fx

def school():
    print("eMobilis")

school()


#Parameters/Variables
def mutiply(x, y):
    print(x*y)

mutiply(34, 10)


def student(Name, Age, Gender):
    print(Name,Age,Gender)

student("lenny", 18, "male" )


def employees(Fullname,Position,age,gender):
    print(Fullname,Position,age,gender)


employees("Glory","Lecturer",30,"female")