#

try:

    n1 = int(input("Enter first number"))

    n2 = int(input("Enter second number"))

    print("Addition : " , n1+n2)

    print("Division : " , n1/n2)

    print("Multiplication :" , n1*n2)

#OR
except(ValueError,ZeroDivisionError) as e:
    print("Error : ",e)
'''


    
'''
except ValueError:

    print("You have given wrong input")
