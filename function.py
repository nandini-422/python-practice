# def say_hello():
#     print("Welcome to Python")
# say_hello()

# def add(a,b):
#     return a+b
# print(add(10,20))
#
# # Write a function area_of_rectangle(length, width) that returns length * width.
# # Call it with values 6 and 4.
# def area_of_rectangle(length, width):
#     return length*width
# print(area_of_rectangle(6,4))

# def operations(a,b,op):
#     l1=lambda x: a+b if op=="+" else a-b if op=="-" else a*b
#     return l1(op)
# print(operations(2,3,input()))

#  *args + RECURSION: Write a recursive function that takes *args of numbers and
#  returns their sum WITHOUT using the built-in sum().
# def rec(*args):
#     if(len(args)==0):
#         return 0
#     return args[0]+rec(*args[1:])
# print(rec(0))
# print(rec(1,2,3))

# DEFAULT + KEYWORD + LAMBDA: Write a function make_greeting(name, prefix='Hello',
# formatter=lambda x: x) that applies formatter to the final greeting string.
# Test with str.upper as the formatter.
# def make_greeting

#  map() + filter() + lambda: Given a list of integers from 1 to 20, use filter() to keep multiples of 3,
#  then use map() to square them. Print the result.
# l=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# l=[]
# for i in range(1,21):
#     l.append(i)
# l1=list(map(lambda x:x**2,list(filter(lambda x:x%3==0,l))))
# print(l1)

#  FUNCTION REFERENCE + HIGHER ORDER: Create a list of lambda functions [double, triple, quadruple].
#  Write a function apply_all(funcs, value) that applies each in sequence and returns the final result.
from functools import reduce
# func=[lambda x:x*2,lambda x: x*3,lambda x:x*4]
# def apply_all(func,val):
#     for i in func:
#         val = i(val)
#     return val
# # print(apply_all(func,1))
# print(apply_all(func,2))

from functools import reduce

# func = [
#     lambda x: x * 2,
#     lambda x: x * 3,
#     lambda x: x * 4
# ]
# def apply_all(func,val):
#     return reduce(lambda x,y:y(x),func,val)
# # print(apply_all(func,1))
# print(apply_all(func,2))

#  **kwargs + reduce(): Write a function weighted_average(**scores)
#  where keys are subjects and values are scores.
#  Use reduce() to compute the average of all values.
from functools import reduce
def weighted_avg(**scores):
    t=reduce(lambda x,y:x+y,scores.values())
    return t/len(scores)
print(weighted_avg(java=90, python=80, c=85))