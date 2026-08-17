'''4.Write a java program that performs the following tasks.
a.Store a number in a variable'''
# a=10
'''b.If value is not in range (100-1000) prints wrong number else follows the steps
c.Check even or odd
d.If even divide the number by 3 and print the remainder
e.If odd divide the number by 2 and print the remainder.'''
# a=int(input())
# if a<100 or a>1000:
#     print("wrong number")
# else:
#     if a%2==0:
#         print("even")
#         print("remainder",a%3)
#     else:
#         print("odd")
#         print("remainder",a%2)
a=int(input())
if a>=100 and a<=1000:
    if a%2==0:
        print("even number")
        print("remainder is",a%3)
    else:
        print("odd number")
        print("remainder is",a%2)
else:
    print("wrong number")