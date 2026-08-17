'''Write a program to perform simple math
based on the user inputs by using Switch condition.(+ , - , * , /)'''
a=int(input())
b=int(input())
c=input()
if c=='+':
    print(a+b)
elif c=='-':
    print(a-b)
elif c=='*':
    print(a*b)
elif c=='//':
    print(a//b)
else:
    print("invalid operator")
#Write a program to print CVCORP for 33 times.
n=int(input())
if(n>=11 and n<=99):
    for i in range(1,n+1):
        print("cvcorp")
else:
    print("invalid input")