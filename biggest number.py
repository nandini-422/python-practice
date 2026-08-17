#Declare and initialize 3 three variable and print the biggest number.
a,b,c=map(int,input("enter three numbers").split())
if(a>b and a>c):
    print("a is biggest number")
elif(b>c):
    print("b is biggest number")
else:
    print("c is biggest number")