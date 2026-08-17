'''Given a list of transactions where each transaction contains a type (credit or debit) and
an amount, write a program to filter only the credit transactions,
 apply a 5% bonus to each transaction amount using map(),
 sort the updated transactions in descending order based on the amount,
 and finally compute the total credited amount using reduce().'''
# from functools import reduce
# transactions = [
#     {"type": "credit", "amount": 1000},
#     {"type": "debit", "amount": 500},
#     {"type": "credit", "amount": 2000}
# ]
# l=list(map(lambda x:x['amount']*5/100, list(filter(lambda x:x['type']=="credit",transactions))))
# l.sort(reverse=True)
# print(l)
# l1 = reduce(lambda x, y: x + y, l)
# print(l1)

'''Given a list of words:
* Filter words that start and end with the same letter
* Convert them to lowercase
* Sort by last character, then length
* Join all words into a single string using reduce()'''
# from functools import reduce
# words=["sres","joj","Nandini","sos","anna","bob"]
# l=list(filter(lambda x:x[0].lower()==x[-1].lower(),words))
# lower=list(map(lambda x:x.lower(),l))
# lower.sort(key=lambda x: (x[-1],len(x)))
# print(l)
# print(lower)
# print(reduce(lambda x,y: x+""+y,lower))

'''4. Given a list of integers, write a program to:
* Filter numbers divisible by 2 but not by 4
* Add 3 to each using map()
* Sort the result in descending order
* Find the product of all elements using reduce()'''
# from functools import reduce
# l=[55,89,35,14,22,4,10]
# m=list(map(lambda x:x+3,list(filter(lambda x: x%2==0 and x%4!=0,l))))
# l1=(sorted(m,reverse=True))
# print(l1)
# l2=reduce(lambda x,y:x*y,l1)
# print(l2)

'''3. Given a list of integers, 
filter numbers divisible by both 2 and 5, 
add 5 to each using map(), 
then find the product using reduce().'''
# from functools import reduce
# l=[55,89,35,14,22,4,10,30]
# l1=list(map(lambda x:x+5,list(filter(lambda x:x%2==0 and x%5==0,l))))
# print(reduce(lambda x,y:x*y,l1))

'''1. Given a list of tuples (name, marks), sort the list:
    * first by marks (descending)
    * then by name (ascending)'''
l=[('Nandini',80),
   ('joshi',90),
   ('sreeya',88),
   ('anu',97)]
# print(sorted(l,key=lambda x:x[1],reverse=True))
# print(sorted(l,key=lambda x:x[0]))
# l1=(sorted(l,key=lambda x:x[1],reverse=True))
# print(l1)
# l2=(sorted(l1,key=lambda x:x[0],reverse=False))
# print(l2)
l.sort(key=lambda x:x[1],reverse=True)
l.sort(key=lambda x:x[0],reverse=False)
print(l)

