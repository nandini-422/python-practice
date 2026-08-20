'''A system wants to track the number of times the login() function is called.
Create a global variable attempts = 0 and
a decorator track_attempts that increments the global variable every time
the login function is executed.
The login() function should accept username and
password as parameters and display "Login attempted by <username>".
Call the function three times with different usernames and passwords,
and finally display the total number of login attempts.
Use the global keyword inside the decorator to modify the global variable.'''
# attempts = 0
# def track_attempts(func):
#     def wrapper(username, password):
#         global attempts
#         attempts += 1
#         return func(username, password)
#     return wrapper
# @track_attempts
# def login(username, password):
#     print(f"Login attempted by {username}")
# login("Sreeya", "pass123")
# login("Nandini", "abc123")
# print("Total login attempts:", attempts)

'''An ATM system has a function withdraw(username, pin, amount). 
Create a decorator authenticate that checks whether 
the username is "admin" and PIN is "1234". 
If authentication is successful, execute the function; otherwise,
display "Invalid credentials". 
The function should maintain a global balance = 10000, deduct the amount
if sufficient balance exists, and display the remaining balance.'''
# balance = 10000
# def authenticate(func):
#     def wrapper(username, pin, amount):
#         if username == "admin" and pin == "1234":
#             return func(username, pin, amount)
#         else:
#             print("Invalid credentials")
#     return wrapper
# @authenticate
# def withdraw(username, pin, amount):
#     global balance
#     if amount <= balance:
#         balance -= amount
#         print("Withdrawal successful")
#         print("Remaining balance:", balance)
#     else:
#         print("Insufficient balance")
# withdraw("admin", "1004", 8000)
# withdraw("admin", "1554", 9000)

'''An online examination system has a function start_exam(username, password, exam_name). 
Create a decorator login_required to authenticate the student and another decorator track_attempt 
to count how many times the exam is started. 
If authentication is successful, display "Exam started for <username>" along with the exam name. 
Finally, display the total number of exam attempts.'''
exam_attempts = 0

def login_required(func):
    def wrapper(username, password, exam_name):
        if username == "student" and password == "123":
            return func(username, password, exam_name)
        else:
            print("Authentication Failed")
    return wrapper

def track_attempt(func):
    def wrapper(username, password, exam_name):
        global exam_attempts
        exam_attempts += 1
        return func(username, password, exam_name)
    return wrapper

@track_attempt
@login_required
def start_exam(username, password, exam_name):
    print(f"Exam started for {username}")
    print("Exam Name:", exam_name)

# Function calls
start_exam("student", "123", "Python")
start_exam("student", "123", "Java")
start_exam("student", "123", "DBMS")

print("Total exam attempts:", exam_attempts)
