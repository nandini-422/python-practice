'''Create a python application to design a function for a food delivery application
where the customer name is taken as the positional arguments where the order type is a default args with in default balue regular
the function should accept multiple food items ordered by the customers using positional arguments and additional details such as
address,payment mode,delivery instructions and discount using keyword arguments the function should display complete summary  display
the customer details, list of ordered and total no of items and all additional items'''
def swiggy(customer_name,order_type="regular",*items,**customer_details):
    print("hi",customer_name)
    print("your order type is",order_type)
    print("your cart")
    for item in items:
        print(item)
    print("Total item is in cart:",len(items))
    print("additional details")
    for detail,description in customer_details.items():
        print(detail,",",description)
'''swiggy("nandini","swiggy one",
       ["Burger",250],["Fries",60],["Coke",40],
       payment_mode="UPI",Delivery_instructions="Don't Ring The Bell",cutlery="yes, provide cutlery")'''
#print(type(swiggy))
zomato=swiggy
zomato("name","zomato gold",
       ['biryani',300],['Gulab Jamun',50],
       payment_mode="UPI")     