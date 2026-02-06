# Create Fibonacci numbers using FOR loop
n = int(input("Enter the limit for Fibonacci series"))

a=1
b=1
print(a,b, end=" ")
for n in range(3,n+1):
    c=a+b
    print(c,end=" ")
    a=b
    b=c
