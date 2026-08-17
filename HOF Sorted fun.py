students=[{'name:':'Alice','score':85},
          {'name:':'joshi','score':95},
          {'name:':'Nandini','score':86},
          {'name:':'sreeya','score':95}]
# l=sorted(students,key=lambda x:x['score'])
# print(l)
print(sorted(students,key=lambda x:x['score'],reverse=True))

l=['candice','jammy','henry','jaam']
l1=list(filter(lambda x:x[0].isupper(),l))
print(l1)

from functools import reduce
n=[1,2,3]
l1=reduce(lambda x,y:x*y,n)
print(l1)

m=[{'name':'sreeya','age':15},
   {'name':'joshi','age':5},
   {'name':'Nandini','age':27},]
l=sorted(m,key=lambda x:x['age'],reverse=True)
print(l)

numbers = list(range(1, 11))
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 1, numbers)))
print(result)

