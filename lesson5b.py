# functions with parameters 
def greet(name):
    print("hi",name)
    print("Good morning",name)
    print("Good BYE",name,"lets meet tommorrow")

greet("Grace")
greet("joe")
greet("mary")
greet("joy")


def add(num1,num2):
    sum=num1+num2
    print("the sum is",sum)

add(80,20)
add(70,40)



def subtraction(num1,num2):
    subtraction=num1-num2
    print("the subtraction is",subtraction)
subtraction(80,20)


def multiplication(num1,num2):
    multiplication=num1*num2
    print("the multiplication is",multiplication)
multiplication(50,50)

def division(num1,num2):
    division=num1//num2
    print("the division is",division)
division(100,5)

def module(num1,num2):
    module=num1%num2
    print("the module is",module)
module(5,85)

def simpleintrest(principle,rate,time):
    simpleintrest=principle*rate*time/100
    print("the simpleintrest is",simpleintrest)
simpleintrest(30000,5,4)

def floordivision(num1,num2):
    division=(num1//num2)
    print("the floordivision is",division)
floordivision(60,20)


def area(num1,num2):
    product=num1*num2
    print("the area of a square is",product)
area(50,30)

def triangle(base,height):
    multiplication=base*height*1/2
    print("the area of triangle is",multiplication)
triangle(30,5)

def bodmassindex(height,weight):
    bmi=weight/(height*height)
    print('the bmi is',bmi)
bodmassindex(50,30)