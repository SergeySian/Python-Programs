
'''
# 1. Write a program to check whether a given number is positive, negative,
#    or zero using nested if-else.
no = int(input("Enter any number"))
if no== 0:
    print("Zero")
elif no< 0:
    print("Negative")
elif no> 0:
    print("Positive")
else:
    print("Fail")
'''

'''
# 2. Greatest of Two Numbers
#    Accept two numbers and use nested if-else to print which one
#    is greater or if they are equal.
no1 = int(input("Enter number 1:"))
no2 = int(input("Enter number 2:"))
if no1== no2:
    print("Numbers are Equal")
elif no2 > no1:
    print("Number 2:", "'", no2, "' is greater then number 1: '", no1,"'")
else:
    print("Number 1:", "'", no1, "' is greater then number 2: '", no2,"'")
'''

'''
# 3. Greatest of Three Numbers
#    Find and print the largest among three given numbers using nested
#    if-else only.
no1 = int(input("Enter number 1:"))
no2 = int(input("Enter number 2:"))
no3 = int(input("Enter number 3:"))
if no1 > no2 and no1 > no3 :
    print("Number 1 is the largest among three given numbers")
elif no2 > no1 and no2 > no3 :
    print("Number 2 is the largest among three given numbers")
elif no3 > no1 and no3 > no2 :
    print("Number 3 is the largest among three given numbers")          
else:
    print(" ")
'''

'''
# 4. Even or Odd and Positive or Negative
#    Check whether a given number is positive or negative, and further
#    whether it is even or odd.
no = int(input("Enter any number"))
if no== 0:
    print("Zero")
elif no< 0:
    print("Negative")
elif no> 0:
    print("Positive")
# even or odd   
if no%2 == 0:
    print("Even")
else:
    print("Odd")    
'''

'''
# 5. Number Range Classification
#    Accept a number and determine:
#    •	If it lies between 1–100, print whether it’s even or odd.
#    •	Otherwise, print “Out of range”.
no = int(input("Enter any number"))
if no in range(1,101) and no%2 == 0 :
    print("The number lies between 1–100 and is Even")
elif no in range(1,101) and no%2 != 0 :
    print("The number lies between 1–100 and is Odd")   
else :     
    print("Out of range")
'''

'''
# 6. Leap Year Check
#    Check whether a given year is a leap year using the leap year rule:
#    •	Divisible by 4,
#    •	But not by 100 unless also divisible by 400.
no = int(input("Enter year in 'xxxx' format"))
if no%4 == 0 or no%400 == 0 :
    print("Leap Year")
elif no%4 != 0 or no%100 != 0 :
    print
    ("Not a Leap Year
    7. Student Grade Evaluation
#    Accept marks and display the grade as per these rules using nested
#    if-else:
#    A+ (≥90), A (≥75), B (≥60), C (≥40), Fail (<40).
mark = int(input("Enter mark"))
if mark >= 90 :
    print("Grade 'A+'")
elif mark >= 75 and mark < 90 :
    print("Grade 'A'")
elif mark >= 60 and mark < 75 :
    print("Grade 'B'")
elif mark >= 40 and mark < 60 :
    print("Grade 'C'")
elif mark < 40 :
    print("Grade: Fail")
'''

'''
# 8. Voting and Driving Eligibility
#   Take age as input and check:
#   •	If below 18 → not eligible for voting.
#   •	If between 18–21 → eligible for voting only.
#   •	If 21 or above → eligible for both voting and driving.
age = int(input("Enter age"))
if age < 18 :
   print ("not eligible for voting")
elif age >= 18 and age <21 :
   print ("eligible for voting only")
elif age >=21 :
   print ("eligible for both voting and driving")
'''


'''
# 9. Accept three sides of a triangle and check whether they form a
#    valid triangle using triangle inequality (the sum of the lengths of any
#    two sides must be greater than or equal to the third side (a+b>c) ).
side1 = int(input("Enter the length of side 1"))
side2 = int(input("Enter the length of side 2"))
side3 = int(input("Enter the length of side 3"))
if side1 < 0 or side2 < 0 or side3 < 0 :
    print("Can't be Negative")
elif (side1 + side2 >= side3) and (side1 + side3 >= side2) and (side2 + side3 >= side1) :
    print ("form a valid triangle")
else :
    print ("Don't form a valid triangle")
'''

'''
# 10. Check if a number is divisible by 2, 3, and 5, and display the
#    combination using nested if-else.  VERSION 1
no = int(input("Enter any number"))
if no%2 == 0 and no%3 == 0 and no%5 == 0 :
    if no%2 == 0 :
        a_=no/2 
        print ("The number", no, "is divisible by 2. Result is: ", a_ )
    if no%3 == 0 :
        b_=no/3 
        print ("The number", no, "is divisible by 3. Result is: ", b_ )
    if no%5 == 0 :
        c_=no/5 
        print ("The number", no, "is divisible by 5. Result is: ", c_ )
        print ("The number", no, "is divisible by 2, 3, and 5.")
else :
         if no%2 != 0 :
             a_=no/2 
             print ("The number", no, "is not divisible by 2. Result is: ", a_ )
         if no%3 != 0 :
            b_=no/3 
            print ("The number", no, "is not divisible by 3. Result is: ", b_ )
         if no%5 != 0 :
            c_=no/5 
            print ("The number", no, "is not divisible by 5. Result is: ", c_ )
            print ("The number", no, "is not divisible by 2, 3, and 5.")
'''

'''
# 10. Check if a number is divisible by 2, 3, and 5, and display the
#    combination using nested if-else.  VERSION 2
no = int(input("Enter any number"))
if no%2 == 0 and no%3 == 0 and no%5 == 0 :
    if no%2 == 0 :
        a_=no/2 
        print ("The number", no, "is divisible by 2. Result is: ", a_ )
    else :
         if no%2 != 0 :
             a_=no/2 
             print ("The number", no, "is not divisible by 2. Result is: ", a_ )

    if no%3 == 0 :
        b_=no/3 
        print ("The number", no, "is divisible by 3. Result is: ", b_ )
    else :
         if no%3 != 0 :
             b_=no/3 
             print ("The number", no, "is not divisible by 3. Result is: ", b_ )

    if no%5 == 0 :
        c_=no/5 
        print ("The number", no, "is divisible by 5. Result is: ", c_ )
        print("a number is divisible by 2, 3, and 5")
    else :
          if no%5 != 0 :
                c_=no/5 
                print ("The number", no, "is not divisible by 5. Result is: ", c_ )
                print("a number is not divisible by 2, 3, and 5")

else:
        print("a number is not divisible by 2, 3, and 5")
'''

'''
# 11. Given three sides, determine whether the triangle is 
#    equilateral (a triangle with all three sides of equal length ),
#    isosceles (if it has at least two sides of equal length),
#    or scalene (all three of its sides have different lengths).
side1 = int(input("Enter the length of side 1"))
side2 = int(input("Enter the length of side 2"))
side3 = int(input("Enter the length of side 3"))
if side1 < 0 or side2 < 0 or side3 < 0 :
    print("Side Can't be Negative")
elif (side1 == side2 and side1 == side3 and side2 == side3) :
    print ("the triangle is equilateral ")
elif (side1 == side2 or side1 == side3 or side2 == side3) :
    print ("the triangle is isosceles ")
else :
    print ("the triangle is scalene ")
'''

''' 
# 12. Accept temperature (°C) and classify it as:
#    •	Freezing (≤0)
#    •	Cold (1–19)
#    •	Warm (20–29)
#    •	Hot (≥30)
tmp = int(input("Enter the temperature"))
if tmp <= 0 :
    print ("temperature is Freezing (≤0)")
elif tmp >= 1 and tmp <= 19 :
    print ("temperature is Cold (1–19)")
elif tmp >= 20 and tmp <= 29 :
    print ("temperature is Warm (20–29)")
elif tmp >= 30 :
    print ("temperature is Hot (≥30)")
'''

'''
# 13. Accept an age and display:
#    •	Child (<13), Teenager (13–19), Adult (20–59), Senior (≥60).
age = int(input("Enter the age"))
if age <= 13 :
    print ("Child (<13)")
elif age >= 13 and age <= 19 :
    print ("Teenager (13–19)")
elif age >= 20 and age <= 59 :
    print ("Adult (20–59)")
elif age >= 60 :
    print ("Senior (≥60)")
'''

'''
# 14. Using ASCII value (integer), determine if it represents:
#    •	Uppercase letter (65–90),
#    •	Lowercase letter (97–122),
#    •	Or non-alphabetic.
ASCII = int(input("Enter the ASCII value (integer)"))
if ASCII >= 65 and ASCII <= 90 :
    print ("Uppercase letter (65–90)")
elif ASCII >= 97 and ASCII <= 122 :
    print ("Lowercase letter (97–122)")
else :
    print ("non-alphabetic")
'''

'''
# 15. Check whether three numbers are all equal, two equal, or all different
no1 = int(input("Enter number 1"))
no2 = int(input("Enter number 2"))
no3 = int(input("Enter number 3"))
if no1==no2 and no1==no3 and no2==no3 :
    print ("three numbers are all equal")
elif no1==no2 or no1==no3 or no2==no3 :
    print ("two numbers are equal")
elif no1!=no2 and no1!=no3 and no2!=no3 :
    print ("all numbers are different")
'''

'''
# 16. Given coordinates (x, y), check whether the point is at:
#    •	Origin (0,0),
#    •	On X-axis,
#    •	On Y-axis,
#    •	Or in a quadrant
x = int(input("Enter X coordinate"))
y = int(input("Enter Y coordinate"))
if x == 0 and y == 0 :
    print ("Origin (0,0)")
elif x != 0 and y == 0 :
    print ("On X-axis")
elif x == 0 and y != 0 :
    print ("On Y-axis")
elif x != 0 and y != 0 :
    print ("in a quadrant")
'''

'''
# 17. Accept purchase amount and print discount rate:
#     •	≥1000 → 20%
#     •	≥500 → 10%
#     •	≥200 → 5%
#     •	Otherwise → No discount
pur_amt = int(input("Enter the purchase amount"))
if pur_amt < 0  :
    print ("Can't be negative")
elif pur_amt >= 1000:
    print ("Discount is 20%")
elif pur_amt >= 500:
    print ("Discount is 10%")
elif pur_amt >= 200:
    print ("Discount is 5%")
else :
    print ("No discount")
'''

'''
# 18. Display exam result as:
#     •	Distinction (≥75),
#     •	First Class (60–74),
#     •	Pass (40–59),
#     •	Fail (<40).
exam_rlt = int(input("Enter exam result"))
if exam_rlt < 0  :
    print ("Can't be negative")
elif exam_rlt >= 75:
    print ("Distinction (≥75)")
elif exam_rlt >= 60 and exam_rlt <= 74 :
    print ("First Class (60–74)")
elif exam_rlt >= 40 and exam_rlt <= 59 :
    print ("Pass (40–59)")
elif exam_rlt <= 40:
    print ("Fail (<40)")
'''

'''   
# 19. Check whether a given year is a century year (divisible by 100),
#     and if it’s also a leap century (divisible by 400)
year = int(input("Enter the year"))
if year%100 == 0 and year%400 == 0 :
    print ("a given year is a century and a leap century year")
else :
    print ("a given year is NOT a century and a leap century year")
'''

'''
# 20. Electricity Bill Category
#     Based on units:
#     •	≤100 → No charge
#     •	101–200 → ₹5 per unit above 100
#     •	200 → ₹10 per unit above 200
elec_bill = int(input("Enter the Electricity Bill"))
if elec_bill < 0  :
    print ("Can't be negative")
elif elec_bill <= 100:
    print ("No charge")
elif elec_bill >= 101 and elec_bill <= 200 :
    print ("₹5 per unit above 100")
elif elec_bill > 200 :
    print ("₹10 per unit above 200")
'''

'''
# 21. Point Inside Square
#     Check whether a coordinate (x, y) lies inside a square of side
#     10 units starting at origin
x = int(input("Enter X coordinate"))
y = int(input("Enter Y coordinate"))
if x >=  0 and x <=10 and y >= 0 and y <=10 :
    print ("a coordinate (x, y) lies inside a square of side 10 units")   
else  :
    print ("a coordinate (x, y) lies outside a square of side 10 units")
'''

'''
# 22. Given cost price and selling price, determine:
#     •	Profit,
#     •	Loss, or
#     •	No profit-no loss
cost_price = int(input("Enter the Cost price"))
selling_price = int(input("Enter the Selling price"))
if cost_price < 0 or selling_price < 0 :
    print ("Can't be negative")
elif selling_price > cost_price :
    print ("Profit")
elif cost_price > selling_price :
    print ("Loss")
elif cost_price == selling_price :
    print ("No profit-no loss")
'''

'''
# 23. Check if a number is divisible by 4, and further check if it’s
#     also divisible by 8
no = int(input("Enter number"))
if no%4 == 0 and no%8 != 0 :
    print ("a number is divisible by 4 and not by 8")
if no%4 == 0 and no%8 == 0 :
    print ("a number is divisible by 4 and by 8")
elif no%4 != 0 and no%8 != 0 : 
    print ("a number is NOT divisible by 4 and by 8")
'''

'''
# 24. Check if a student is eligible for scholarship:
#     •	Marks ≥80, and
#     •	Family income < ₹40,000
marks = int(input("Enter student Marks"))
family_income = int(input("Enter Family income"))
if marks < 0 or family_income < 0 :
    print ("Can't be negative")
elif marks >= 80 and family_income <= 40000 :
    print ("student is eligible for scholarship")
else :
    print ("student is NOT eligible for scholarship")
'''


# 25. Accept length and breadth:
#     •	If equal → check if area > 25 (large square) or ≤25 (small square).
#     •	If not equal → check if area > 25 (large rectangle) or ≤25 (small rectangle).
length = int(input("Enter length"))
breadth = int(input("Enter breadth"))
if length < 0 or breadth < 0 :
    print ("Can't be negative")
elif length == breadth :
    if length > 25 and breadth > 25 :
        print ("large square")
    else :
        print ("small square")
else :
    if length*breadth > 25 :
        print ("large rectangle")
    else :
        print ("small rectangle")




    
