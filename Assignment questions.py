#Shallow copy and Deep copy
# import copy
# l=[[1,2],[3,4],[5,6]]
# shallow_copy=copy.copy(l)
# shallow_copy[0][0]=10
# print(shallow_copy)
# deep_copy=copy.deepcopy(l)
# deep_copy[2][1]=9
# print(deep_copy)
# print(l)
#
# # #calculate total price
# def calculate_price(price,tax=5,discount=0):
#     total_price=(price+tax)-discount
#     print(total_price)
# calculate_price(1000)
# calculate_price(1000,15)
# calculate_price(1000,20,10)
#
# # #creating a profile
# def create_profile(name,*skills,**details):
#     print(name)
#     for skill in skills:
#         print(skill)
#     for detail in details:
#         print(detail)
# create_profile("Nandini",
#                'Java','Python','SQL',
#                age=21,city='Guntur',experience=2)

#math operations
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
operations={
    '+':add,
    '-':sub,
    '*':mul
}
op=input("Enter operation:")
print(operations[op](20,30))