def isEven(x):
    if x%2==0:
        return True
    else:
        return False
l=[17,29,14,9,6,4]
even=list(filter(isEven,l))
print(even)

#e-commerce
prices=[100,200,250,300,450,1000,2500,5000]
higher_price=list(filter(lambda x: x>500,prices))
print(higher_price)

#Given a list of integers, use filter() to select numbers greater than 50
num=[10,20,80,70,50,500,25,500000,10000]
val=list(filter(lambda x: x>50,num))
print(val)

#- Use filter() with a lambda function to select numbers that are multiples of 4.
nums=[10,20,80,70,50,500,25,500000,10000]
mul4=list(filter(lambda x: x%4==0,nums))
print(mul4)