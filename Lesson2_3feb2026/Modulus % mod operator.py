# Modulus % mod operator
# Returns the remainder
#
'''
a = int(input("Enter first number"))
b = int(input("Enter second number"))
print ("Modulus or reminder:", a%b)

#How many weeks and days in '30 days'?
days = int(input("Enter total number of days"))
print("Total weeks : " , days//7)     # // excludes decimals
print("days : " , days%7)
'''

no = int(input("Enter any 3 digit number")) # 952
print(no%10, end="") # 2     #without "end" it will be printed in next line
no=no//10    #95             # '//' is floor devision
print(no%10,end="")  #5
no=no//10  # 9               # '//' is floor devision
print(no)  #9
#Print tesult is: 259


