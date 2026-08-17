#write a function say_hello that prints welcome to python
def say_hello():
    print("Welcome to python")
say_hello()
#write a function add(a,b) that return sum of 2 numbers
def add(a,b):
    print("This is add method")
    print(a+b)
add(1,2)
#what is the output of a function that has no return statement ? write a function to verify this?
#write a function area of rectangle(length,width) that returns length * width.call it with values 6 and 4?
def area_of_rectangle(length,width):
    x=length*width
    return x
print(area_of_rectangle(6,4))
area=area_of_rectangle(6,4)
print(area)
#explain in your words:why do we use functions instead of writing the code directly?