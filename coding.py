#Write a program to convert kg to g. (Input 5.6kg print in grams)
a=5.6
print(a*1000)
#Write a program to covert temperature from degree C to F. (Input 80C)
a=80
print((80*9/5)+32)
a=int(input("enter a number"))
b=(a*9/5)+32
print(b)
#Declare and initialize 3 three variable and print the biggest number.
a,b,c=map(int,input("enter three numbers").split())
if(a>b and a>c):
    print("a is biggest number")
elif(b>c):
    print("b is biggest number")
else:
    print("c is biggest number")

'''4.Write a java program that performs the following tasks.
a.Store a number in a variable'''
a=10
'''b.If value is not in range (100-1000) prints wrong number else follows the steps
c.Check even or odd
d.If even divide the number by 3 and print the remainder
e.If odd divide the number by 2 and print the remainder.'''
a=int(input())
if a<100 or a>1000:
    print("wrong number")
else:
    if a%2==0:
        print("even")
        print("remainder",a%3)
    else:
        print("odd")
        print("remainder",a%2)
'''Declare & initialize a number. 
Check whether the number is in range 0-100 or not
If not in range print invalid input
Else – if the number is in range 91-100 then print Super Smart, 
81-90 print Smart,
71-80 print smart enough, 
61-70 print just smart, 
36-60 print no smart, 
0-35 print dump.'''
a=int(input())
if a<0 or a>100:
    print("Invalid input")
else:
    if a >= 91 and a <= 100:
        print("super smart")
    elif a >= 81 and a <= 90:
        print("smart")
    elif a >= 71 and a <= 80:
        print("smart enough")
    elif a >= 61 and a <= 70:
        print("just smart")
    elif a >= 36 and a <= 60:
        print("no smart")
    else:
        print("Dump")
'''Write a program to perform simple math 
based on the user inputs by using Switch condition.(+ , - , * , /)'''
#Write a program to print CVCORP for 33 times.
a=33
for i in range(a):
    print("CVCORP")
#8.Write a program to print all numbers which are divisible by 11 from 250 to 550.