#Use map() to convert a list of temperatures in Celsius to Fahrenheit. Formula: F = (C × 9/5) + 32
# l1=[80,90,6,5]
# temp=list(map(lambda c:(c+9/5)+32,l1))
# print(temp)
#
# # Use filter() to extract all words from a list that start with a capital letter.
# l=['Sreeya','nandini','Joshi','Nandu','joshi','sri']
# l2=list(filter(lambda x:x[0].isupper(),l))
# print(l2)

# Use reduce() to find the product of all numbers in a list: [1, 2, 3, 4, 5] → 120
from functools import reduce
l = [1, 2, 3, 4, 5]
print(reduce(lambda x, y: x * y, l))

# Sort a list of tuples (name, age) by age in descending order using sorted() with a lambda key.
m=[{'name':'sreeya','age':15},
   {'name':'joshi','age':5},
   {'name':'Nandini','age':27},]
l=sorted(m,key=lambda x:x['age'],reverse=True)
print(l)

#   Chain map() and filter(): from [1..10], first filter out odds, then square the remaining evens.
numbers = list(range(1, 11))
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 1, numbers)))
print(result)

#  Use reduce() to find the longest string in a list: ['cat', 'elephant', 'dog', 'rhinoceros']
l=['cat', 'elephant', 'dog', 'rhinoceros']
print(reduce(lambda x, y: x if len(x) > len(y) else y, l))

