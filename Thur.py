#positional arguments
def add(*args):
    print(args)
    print(type(args))
add(10,20,30)

def add(*l):
    sum=0
    for i in l:
        sum+=i
    print(sum)
add(10,20,30)
add(10,20,30,40,50)

def emp_details(**kwargs):
    print(kwargs)
emp_details(emp_name="nandini",emp_id=3884,emp_salary=50000000)
emp_details(emp_name="joshi",emp_id=3844,emp_salary=5000078,emp_designation="HR",emp_department="HR & RD")
emp_details(emp_name="sreeya",emp_id=3834,emp_salary=5000070,emp_designation="MD",emp_department="Infosys company")

#write a function multiply_all(*args) that returns the product of all numbers passed
def multiply_all(*args):
    prod=1
    for i in args:
        prod=prod*i
    print(prod)
multiply_all(10,20,30)

#create a function display_tags(*kwargs) that prints each keyword value pair on its own line