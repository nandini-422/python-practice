'''
Design a Python program for a supermarket billing system.
Create a function calculate_total(prices) that accepts the prices of multiple items and returns their total cost.
Then define a function apply_discount(*amount) that applies a 10% discount if the total exceeds 1500.
Finally, create a function final_bill(*details) that accepts keyword arguments such as amount, tax, and packing_charge, and returns the final payable bill.
Display the final amount using a single nested function call.
'''
def calculate_total(*charges):
    total=0
    for charge in charges:
        total+=charge
    return total
def apply_discount(*price):
    total = price[0]
    if total > 1500:
        return total - (total * 0.10)
    return total
def final_bill(**details):
    total_bill=0
    for service,charge in details.items():
        print(service,":",charge)
        total_bill+=charge
    print("Your final bill is this : Rs.",total_bill)
# item1=int(input("Enter the number of items:"))
# item2=int(input("Enter the number of items:"))
# item3=int(input("Enter the number of items:"))
# total=calculate_total(item1,item2,item3)
# total=apply_discount(total)
#final_bill(total_bill=total,packaging_charges=250,shipping_charges=300,GST=200)
final_bill(
    total_bill=apply_discount(
        calculate_total(
            int(input("Enter the first item price:")),
            int(input("Enter the second item price:")),
            int(input("Enter the third item price:"))
        )
    ),
    packaging_charges=250,
    shipping_charges=300,
    GST=200
)