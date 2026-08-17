'''Given a list of tuples (name, marks), sort the list:
    first by marks (descending)
    then by name (ascending)'''
# list=[('Nandini',97),('sreeya',98),('joshi',99)]
# l1=sorted(list,key=lambda x:x[1],reverse=True)
# print(l1)
# l2=sorted(list,key=lambda x:x[0])
# print(l2)

'''Given a list of strings, sort them based on:
    * length of string
    * and then alphabetically'''
'''Given a list of integers, filter numbers divisible by both 2 and 5, 
add 5 to each using map(), then find the product using reduce().'''
from functools import reduce
l=[25,10,20,56,35,2,5,30,40]
l1=list(map(lambda x:x+5,list(filter(lambda x:x%2==0 and x%5==0,l))))
print(l1)
print(reduce(lambda x,y:x*y,l)) 