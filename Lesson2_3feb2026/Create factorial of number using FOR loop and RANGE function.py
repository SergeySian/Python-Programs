#factorial of number is product of all numbers from 1 to that number

 

'''
no    fact     i

5    120       

'''

no = int(input("Enter any number"))
fact = 1
for i in range(1,no+1):
    fact = fact * i
print("Factorial : " , fact)
