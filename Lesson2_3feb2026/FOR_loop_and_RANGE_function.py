'''
for variable in sequence:

    statements

'''

'''
for ch in "Hello World":
    print(ch)
'''

'''
range(number)
range(start,end)
range(start,end,step)
'''

'''
for no in range(10):   # Last number in range is excluded
    print(no)

'''

'''
for no in range(1,11):
    print(no)
'''

'''
for m in range(1,20,3):
    print(m)               # Print numbers from 1 to 20 incremented by 3
'''

'''
for m in range(-10,0):
    print(m)             # Print from '-10' to '-1'
'''

'''
no = int(input("Enter any number"))
for x in range(1,no+1):         # Print numbers from "1" to 'no'
    print(x)
'''

 
'''
list1 = [10,20,30,40,50,60,70]
for n in list1:               # Print numbers in a 'list'
    print(n)
'''

#Count number of vowels in a string
s1 = "Welcome to Python Programming"
count = 0 
for ch in s1:
    if ch in "aeiouAEIOU":
        count = count+1
print("Total vowels : " , count)
 
