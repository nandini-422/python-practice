# (1). PARAMETERS + LAMBDA: Write a function apply_operation(a, b, op) where op is a lambda. Call it with operations for add, subtract, and multiply.
# def operations(a,b,op):
#     l1=lambda op:a+b if op=='+' else a-b if op=='-' else a*b
#     return l1(op)
# print(operations(int(input()),int(input()),input()))
#                                       (or)
# def apply_operations(a,b,op):
#     return op(a,b)
# print(apply_operations(10,20,lambda a,b: a-b))
#                                      (or)
# def apply_operations(a,b,op):
#     for i in op:
#         print(i(a,b))
# print(apply_operations(10,20,[lambda x,y:x+y,lambda x,y:x-y,lambda x,y:x*y,lambda x,y:x/y]))

# (2). *args + RECURSION: Write a recursive function that takes *args of numbers and returns their sum WITHOUT using the built-in sum().
# def rec(*args):
#     if(len(args)==0):
#         return 0
#     return args[0]+rec(*args[1:])
# print(rec())
# print(rec(1,5,6,4,9))
# print(rec(1,2,3,4,5))

# (3). DEFAULT + KEYWORD + LAMBDA: Write a function make_greeting(name, prefix='Hello', formatter=lambda x: x) that applies formatter to the final greeting string. Test with str.upper as the formatter.
# def make_greeting(name,prefix="hello",formatter=lambda x: x):
#     s=prefix+' '+name
#     return formatter(s)
# print(make_greeting("alice",
#            prefix="hi",
#            formatter=lambda x:x.upper()))

# (4). map() + filter() + lambda: Given a list of integers from 1 to 20, use filter() to keep multiples of 3, then use map() to square them. Print the result.
# l=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# l=[]
# for i in range(1,21):
#     l.append(i)
# l1=list(map(lambda x:x**2,list(filter(lambda x: x%3==0,l))))
# print(l1)

# (5). FUNCTION REFERENCE + HIGHER ORDER: Create a list of lambda functions [double, triple, quadruple]. Write a function apply_all(funcs, value) that applies each in sequence and returns the final result.
# funcs=[lambda x:x*2,lambda x:x*3,lambda x:x*4]
# def apply_all(funcs,value):
#     for i in funcs:
#         value = i(value)
#     return value
# print(apply_all(funcs,2))
#                               (or)
# from functools import reduce
# funcs=[lambda x:x*2,
#        lambda x:x*3,
#        lambda x:x*4]
# def apply_all(funcs,value):
#     return reduce(lambda val,f:f(val),funcs,value)
# print(apply_all(funcs,2))

# (7). *kwargs + reduce(): Write a function weighted_average(*scores) where keys are subjects and values are scores. Use reduce() to compute the average of all values.
# def weighted_average(**scores):
#     total=reduce(lambda x,y: x+y,scores.values())
#     return total/len(scores)
# print(weighted_average(java=89,python=98,SQL=95))

# (10).  ALL CONCEPTS: Write a function calculator(*args, operation='add', **options) that:
# (a) uses *args to collect numbers,
# (b) uses a default 'add' operation,
# (c) supports operations: 'add', 'multiply', 'max', 'min' using a dict of lambda functions,
# (d) if options contains show_steps=True, prints each step of the calculation.
def calculation(*args,operation='add',**options):
    op={'add': lambda a,b: a+b,
        'mul': lambda a,b: a*b,
        'max': lambda a,b: a if a>b else b,
        'min': lambda a,b: a if a<b else b,}
    func = op[operation]
    res=args[0]
    for i in args[1:]:
        if options.get('show_steps'):
            print(res,i,operation,":",func(res,i))
        res = func(res, i)
        return res
    else:
        print(func(res,i))

calculation(22,10,15,14,operation="add",show_steps=True)
calculation(22,10,15,14,operation="add",show_steps=False)