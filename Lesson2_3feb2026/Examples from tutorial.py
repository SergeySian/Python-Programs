
'''
#1. Check positive or negative (Uses simple if-else)
n = int(input("Enter number: "))
if n > 0:
 print("Positive")
else:
 print("Negative or Zero")

 
#2. Check even or odd (Uses relational + modulus)
n = int(input("Enter number: "))
if n % 2 == 0:
 print("Even")
else:
 print("Odd")


#3. Largest of two numbers (Conditional logic)
a = int(input("Enter a: "))
b = int(input("Enter b: "))
print(a if a > b else b)


#4. Largest of three numbers (Logical AND)
a = int(input())
b = int(input())
c = int(input())
if a>b and a>c:
 print(a)
elif b>c:
 print(b)
else:
 print(c)



#5. Print numbers 1 to 10 (for loop with range)
for i in range(1,11):
 print(i)

 
#6. Print even numbers
for i in range(2,21,2):
 print(i)


#7. Sum of first N numbers (Accumulator variable)
n = int(input())     # when n=4 result is: 1+2+3+4=10
s = 0
for i in range(1,n+1):
 s += i
print(s)


#8. Factorial (while loop)
n = int(input())    #when n=3 the result is: 1*2*3=6
fact = 1            #when n=3 the result is: 1*2*3*4=24
while n > 0:
 fact *= n
 n -= 1
print(fact)


#9. Reverse a number
n = int(input())    #when n=567 the result is: 765
rev = 0
while n > 0:
 rev = rev*10 + n%10
 n //= 10
print(rev)


#10. Palindrome number
n = int(input())      # when n=6 the result is Palindrome
temp = n              #when n=76 the result is Not Palindrome
rev = 0
while n > 0:
 rev = rev*10 + n%10
 n //= 10
print("Palindrome" if temp==rev else "Not Palindrome")


#11. Multiplication table
n = int(input())
for i in range(1,11):
 print(n,"x",i,"=",n*i)
'''
 
#12. Count digits (infinity loop
n = int(input())
count = 0
while n > 0:
 count += 1
 n //= 1
 print(count)
'''

#

'''
