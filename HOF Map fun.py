#MAP
#syntax: map(function,iterable)
# l=[1,2,3,4]
# p=list(map(lambda x:x**2,l))
# print(p)

# def square(x):
#     return x**2
# x=list(map(square,l))
# print(x)

# l1=[2,3,6,8,10]
# s=list(map(lambda x: x//2,l1))
# print(s)

l=[100,200,250,370]
# def addtax(x):
#     return x+x*0.1
tax=list(map(lambda x: x+x*0.1,l))
print(tax)

#A list of usernames is stored in lowercase. Use map() to format them so that the first letter is uppercase.
username={'alice','bob','henry'}
update=list(map(lambda x: x.capitalize(),username))
print(update)

#Write a program that uses map() to calculate the length of each word in a list of strings.
usernames=['alice','bob','henry']
lengths=list(map(lambda x: len(x),usernames))
print(lengths)

#Use map() with a lambda function to multiply each number in a list by 5.
l=[10,20,3,7,4,9,]
mul5=list(map(lambda x: x*5,l))
print(mul5)

l=[10,20,3,7,4,9,]
# l1=list(map(lambda x:x**2,l))
#l2=list(filter(lambda x:x%4==0,l))
l2=list(filter(lambda x:x%4==0,list(map(lambda x:x**2,l))))
print(l2)