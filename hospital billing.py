#create a python application to develop a  simple hospital billing system design functions like calculate bill with positional arguments or arbitrary arguments charges of variable or arbitrary type and another function applies insurance with keyword arguments of arbitrary type create another function add taxes with keyword arguments or arbitrary type  the program should accept multiply charges like consult, treatment, tests, apply insurance reduction and then add tax
def calculate_bill(*bill):
    total_bill=0
    for i in bill:
        total_bill+=i
    return total_bill
def apply_insurance(amount,**insurance):
    total_claim=0
    for key,value in insurance.items():
        print(key,":",value)
        total_claim+=value
    return amount-total_claim
def calculate_taxes(amount,**tax):
    total_tax=0
    for key,value in tax:
        print(key,":",value)
        total_tax+=value
    return amount+total_tax
print(calculate_taxes(apply_insurance(calculate_bill(500, 2000, 20000), LIC=1000, Star=4500), SGST=100, CGST=200))