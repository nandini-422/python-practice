#Given a list of product prices, write a program to filter prices above ₹500,
# then apply a 10% discount using map(), and compute the final total bill using reduce().
# from functools import reduce
# l=[600,66,80,35,40]
# l1=list(map(lambda x: x*(10/100),list(filter(lambda x:x>500,l))))
# print(reduce(lambda x,y:x+y,l1))

#Given a list of numbers, write a program to filter negative numbers,
# then convert them into positive numbers using map(), and find their sum using reduce().
# from functools import reduce
# l=[10,20,30,40,50,-6,-4,-22]
# l1=list(map(lambda x:abs(x),list(filter(lambda x:x<0,l))))
# print(reduce(lambda x,y:x+y,l1))
# print(l1)

'''Given a list of integers,
write a program to filter numbers less than 50,
then multiply each by 3 using map(), and determine the maximum value using reduce().'''
from functools import reduce
l=[200,1,2,67,53,4,3]
l1=list(map(lambda x:x*3,list(filter(lambda x:x<50,l))))
l2=reduce(lambda x,y:x if x>y else y,l1)
print(l2)

'''Given a list of words, write a program to filter words with length greater than 3, 
then convert them to uppercase using map(), and concatenate them into a single string using reduce().'''
# l=['joshi','sreeya','nandini','bob','alice']
# l1=list(map(lambda x:x.capitalize(),list(filter(lambda x:len(x)>3,l))))
# print(reduce(lambda x,y:x+y,l1))

'''A data analysis system stores a list of integers. 
Write a program to filter odd numbers, square each using map(), 
and compute their sum using reduce().'''   
l=[200,1,2,67,53,4,3]
l1=list(map(lambda x:x**2,list(filter(lambda x:x%2==1,l))))
print(reduce(lambda x,y:x+y,l1))

'''A company tracks employee salaries. 
Write a program to filter salaries greater than ₹30,000, increase them by 15% using map(), 
and compute the total salary expenditure using reduce()'''
# l=[70000,5000,35000,25000,40000]
# l1=list(map(lambda x: x*(15/100)+x,list(filter(lambda x:x>30000,l))))
# print(reduce(lambda x,y:x+y,l1))
#
# '''An e-commerce platform stores product prices in a list.
# Write a program to filter products priced above ₹500,
# apply a 10% discount to those products using map(),
# and then calculate the total bill amount using reduce().'''
# # l=[600,66,80,35,40]
# l1=list(map(lambda x: x*(10/100)+x,list(filter(lambda x:x>500,l))))
# print(reduce(lambda x,y:x+y,l1))

''' banking system stores transaction amounts. 
Write a program to filter only credit transactions (positive values), 
apply a processing bonus of ₹10 to each using map(), 
and calculate the total credited amount using reduce().'''
# l=[10,20,30,40,50,-6,-4,-22]
# l1=list(map(lambda x:x+10,list(filter(lambda x:x>0,l))))
# print(reduce(lambda x,y:x+y,l1))
