
# Homework for Day 4 Python Batch


# 1. Reverse number
no = int(input("Enter any number"))
def reverse(no):
    rev = 0
    while no>0:
        d = no%10
        rev = rev*10 + d
        no = no//10
    return rev
a=reverse(no)
print (a)



# 2. Create Fibonacci series
#n = int(input("Enter the limit for Fibonacci series"))
def fibonacci(no):
    n = int(input("Enter the limit for Fibonacci series"))
    a=1
    b=1
    print(a,b, end=" ")
    for n in range(3,n+1):
        c=a+b
        print(c,end=" ")
        a=b
        b=c   
#fibonacci(n)              # Call defined function



# Check if it's a Prime number
# To take input from the user
#no = int(input("Enter any number"))
def prime(no):
  #  num = 29

# define a flag variable
    flag = False

    if no == 0 or no == 1:
        print(no, "is not a prime number")
    elif no > 1:
        # check for factors
        for i in range(2, no):
            if (no % i) == 0:
                # if factor is found, set flag to True
                flag = True
                # break out of loop
                break

        # check if flag is True
        if flag:
            print(no, "is not a prime number")
        else:
            print(no, "is a prime number")

#prime(no)        # Call defined function



def palindrome(no):
    r = reverse(no)
    if r == no:
        print("Palidrome")
    else:
        print("Not Palindrome")


while True:
    print("1. Reverse of number ")
    print("2. Fibonacci series")
    print("3. Prime number ")
    print("4. Palindrome number")
    print("5. Exit")
    ch = int(input("Enter your choice"))
    if ch==1:
        no = int(input("Enter the number to reverse"))
        r = reverse(no)
        print("Reverse : " , r)
    elif ch==2:
        no = int(input("Enter the limit for Fibonacci"))
        fibonacci(no)
    elif ch==3:
        no = int(input("Enter the number to check for Prime number"))
        prime(no)
    elif ch==4:
        no = int(input("Enter the number to check for Palindrome number"))
        palindrome(no)
    else:
        break
    if ch==5:
        exit()
        
