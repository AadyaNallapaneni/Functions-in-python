def add(x,y):
    return x+y
def subract(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    return x/y
  
a=int(input("Enter First Number"))
b=int(input("Enter second number"))
print("Sum ",add(a,b))
print("Difference",subract(a,b))
print("product",multiplication(a,b))
print("Quotient",division (a,b))