'''
programming constructs

branching statements  if,  if.. else,  if .. elif... else

                      match case 

looping statements

    while ,   for

if condition:
    statements    # indented

'''


'''
no = int(input("Enter any number"))
if no%2 == 0:
    print("Even")
else:
    print("Odd")
'''


'''
temp = float(input("Enter the temperature in fahrenheit"))
if temp<=20:
    print("It's too cold")
else:
    print("It's normal weather")
'''


'''
marks = 85
if marks >= 90:
    print("A+")
elif marks >= 75:
    print("A")
elif marks >= 60:
    print("B")
else:
    print("Fail")
'''


# qty >100 -> 20%  qty>50 -> 10%  qty>20 -> 5% otherwise no discount
qty = int(input("Enter the quantity"))
if qty>=100:
    print("20% discount")
elif qty>=50:
    print("10% discount")
elif qty>=20:
    print("5% discount")
else:
    print("No discount")


