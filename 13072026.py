# def say_hi(name):
#     print("hi",name)
# greet=say_hi
# greet("nandu")
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
calculate=[add,sub,mul]
#print(calculate[0](10,20))
operations={
    '+':add,
    '-':sub,
    '*':mul
}
op=input("Enter operation:")
print(operations[op](20,30))
# def square(a):
#     return a**2
# def double(func,value):
#     return func(func(value))
# print(double(square,10))
#print(double(cube,3))