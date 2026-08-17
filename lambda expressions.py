add1=lambda a,b:a+b
print(add1(10,20))

square=lambda a: a**2
print(square(5))
print(square(4))

cube=lambda a:a**3
print(cube(5))
print(cube(4))

larger=lambda a,b:a if a>b else b
print(larger(40,20))

eo=lambda x:"even" if x%2==0 else "odd"
print(eo(18))
print(eo(97))

l=[3,7,4,6,29,9,14,6]
l.sort(key=lambda x:x)
print(l)

l=[3,7,4,6,29,9,14,4]
l.sort(key=lambda x:-x)
print(l)

#can a lambda function call another function inside it
#write an example
add=lambda x,y :x+y
multiply=lambda a,b:a*b+add(a,b)
print(multiply(10,20))

#to calculate simple interest
si=lambda p,t,r:(p*t*r)/100
print(si(1000,200,60))

#c to F
temp=lambda c:(c+9/5)+32
print(temp(5))

#electricity bill
bill=lambda x: "5/units" if x<=100 else "8/units"
print(bill(10))

#login check
login=lambda x,y: "login successful" if x=="admin" and y==1234 else "Invalid"
print(login("nandini",5624))
print(login("admin",1234))