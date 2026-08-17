from functools import reduce
l=[{'name':'joshi','score':80},
   {'name':'Nandini','score':55},
   {'name':'sreeya','score':85},
   {'name':'anu','score':88}]
res=list(filter(lambda x:x['score']>60,l))
print(res)
grade=list(map(lambda x:{**x,'grade':'pass'},res))
print(grade)
l1=sorted(grade,key=lambda x:x['score'],reverse=True)
print(l1)
print(reduce(lambda x,y:x+y['score'],l1,0))