#write a function(base,exponent=2) that return base^exponent.Test with one and two arguments
def power(base,exponent=2):
    return base**exponent
print(power(3))
print(power(3,2))
print(power(base=4))
print(power(exponent=3,base=4))
#Create a function connect (host, port=3306,protocol ='TCP'and call it with various combinations
def connect(host,port=3306,protocol='TCP'):
    print("connecting to port :",port)
    print("using protocol :",protocol)
    print("host :",host)
connect("loaclhost")
connect("loaclhost",1234)
connect("localhost",9870,"SMTP")
connect(host="abc")
connect(host="xyz",protocol="HTTP")
connect(host="dijf",port="234",protocol="HTTP")
#sum
def add(*args):
    sum=0
    for i in args:
        sum+=i
    return sum
print(add(10,20,30)) 
print(add(1,2,3,4,5))

#Food order
def order_details(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} is {value}")
# what is the syntax error in: def func(name='Guest',age)? fix it