'''Declare & initialize a number.
Check whether the number is in range 0-100 or not
If not in range print invalid input
Else – if the number is in range 91-100 then print Super Smart,
81-90 print Smart,
71-80 print smart enough,
61-70 print just smart,
36-60 print no smart,
0-35 print dump.'''
a=int(input())
if a<0 or a>100:
    print("Invalid input")
else:
    if a >= 91 and a <= 100:
        print("super smart")
    elif a >= 81 and a <= 90:
        print("smart")
    elif a >= 71 and a <= 80:
        print("smart enough")
    elif a >= 61 and a <= 70:
        print("just smart")
    elif a >= 36 and a <= 60:
        print("no smart")
    else:
        print("Dump")