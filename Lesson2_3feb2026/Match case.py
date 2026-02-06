#Match case
import math       #define/call 'math' package which has a 'sqrt' function


print("1. Positive or negative")
print("2. Reverse number")
print("3. Square of number")
print("4. Cube of number")
print("5. Square root of number")


opt = int(input("Enter your option "))

no = int(input("Enter the number"))

match opt:
    case 1:
        if no>0:
            print("Positive")
        else:
            print("Negative")
    case 2:
        print("Reverse of the number : " , str(no)[::-1])
    case 3:
        print("Square of number : " , no**2)
    case 4:
        print("Cube of number : " , no**3)
    case 5:
        print("Square root of number :", math.sqrt(no))
    case _:                     # if case != 1,2,3,4,5
        print("Invalid option")
