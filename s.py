def mul(a,b,c):
    return a*b*c
print(mul(2,3,4))

def multiply(a,b,c):
    return a*b*c
x = multiply(10,20,30)
print(x)

def describe_pet(animal, name):
    print("My " + animal + " is named " + name)
describe_pet("Dog", "Sonu")

def power(base, exponent):
    return base ** exponent
print(power(3,2))

def full_name(first, middle, last):
    return first + ' ' + middle + ' ' + last
print(full_name("Shiva", "mani", "gopal"))

#create a python application with three function with three parameters
def cal_bill(price,quantity):
    total=price * quantity
    if total < 200:
        print("adding 40rs small cart fee...")
        return total+40
    return total
print(cal_bill(int(input("enter the price")),int(input("enter the quantity"))))

def total(sub1,sub2,sub3):
    return sub1+sub2+sub3
def avg(total):
    return total//3
def grade(avg):
    if avg>=85:
        return "A"
    elif avg>=75:
        return "B"
    elif avg>=65:
        return "C"
    elif avg>=50:
        return "D"
    return "Fail"
print(grade(avg(total(int(input("Enter sub1 marks:")),int(input("Enter sub2 marks:")),int(input("Enter sub3 marks:"))))))



def withdraw(amt,cur_bal):
    if(amt>cur_bal):
        return "Insufficient funds"
    return cur_bal - amt
bal=int(input("enter your balance"))
final_bal=withdraw(20000,bal)


def learn(name,skill):
    print(name,"is learning",skill)
# positional arguments
learn("Gowtham","SQL")
learn("SQL","Gowtham")
# keyword arguments
learn(skill="SQL",name="Gowtham")

def objective(name,strength1,strength2, strength3):
    print("My name is ",name)
    print("My strengths are ",strength1,strength2,strength3)
objective("Joshitha","hardworking;","quick learner;","adaptable;")
objective(strength1="quick learner;",name="Joshitha",strength2="adaptable;",strength3="hardworking;")

def trip_details(driver,pick_loc,drop_loc,total_price):
    print("Driver name is :",driver)
    print("Pick-up location is :",pick_loc)
    print("Drop location is :",drop_loc)
    print("Total price is :",total_price)
trip_details("Krishna","KPHB","JNTU",11)
trip_details(11,"KPHB","JNTU","Krishna")
trip_details(driver="Krishna",drop_loc="JNTU",total_price=11,pick_loc="KPHB")

def bio(first_name,last_name,age):
    print("your first name is :",first_name)
    print("your last name is :",last_name)
    print("your age is :",age)
bio("Vaka","Joshitha Ramani",21)

def final_amt(amt,dis_amt):
    return amt - dis_amt
print(final_amt(1000,200))
print(final_amt(100,2000))
print(final_amt(dis_amt=100,amt=2000))

def power(base,exp=2):
    print("The power is :",base ** exp)
power(3,2)
power(3,exp=5)
power(exp=3,base=3)
power(6)