'''Given a list of product prices, write a program to:
* Filter prices greater than ₹500
* Apply a 10% discount to the filtered prices using map()'''
# l=[1000,100,208,350,600,700,2000]
# prices500=list(filter(lambda x:x>500,l))
# print(prices500)

'''Given a list of integers, 
write a program to filter even numbers and then multiply each of them by 3 using a single pipeline.'''
# l=[20,40,50,60,3,8]
# l1=list(filter(lambda x:x%2==0,list(map(lambda x:x*3,l))))
# print(l1)

'''Given a list of numbers, 
write a program to filter numbers greater than 20 and then square each of the filtered numbers using map()'''
# num=[40,50,30,8,9,100,88]
# num2=list(map(lambda x:x**2,list(filter(lambda x:x>20,num))))
# print(num2)

'''Given a list of words, write a program to filter words whose length is greater than 4 and 
then convert those words into uppercase using a single pipeline.'''
# l=['alice','joshi','nandini','sreeya','pre','sru']
# l1=list(filter(lambda x: len(x)>4,list(map(lambda x:x.capitalize(),l))))
# print(l1)

'''Given a list of integers, 
write a program to filter numbers divisible by 5 and then add 10 to each of the filtered numbers.'''
# num=[40,50,30,8,9,100,88]
# l2=list(filter(lambda x:x%5==0,list(map(lambda x:x+10,num))))
# print(l2)

'''Given a list of student marks, 
write a program to filter students who scored more than 40 and then increase their marks by 5 using map()'''
num=[99,80,79,92,60,35,35,20]
# l2=list(filter(lambda x:x>40,num))
l3=list(filter(lambda x:x>40,map(lambda x:x+5,num)))
# print(l2)
print(l3)