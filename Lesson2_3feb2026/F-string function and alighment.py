#F-string function and alighment
print("{:<10} {:>5}".format("Name", "Age"))
print("{:<10} {:>5}".format("Megha", 23))


# The below code does the same as above 
name="Megha"
age=23
print(f"{"Name":<10} {"Age":>5}")   # <10 is left alighment (10 digits space)
print(f"{name:<10} {age:>5}")       # >5 is right alighment (5 digits space)

#F-string and calculation
m1 = int(input("Enter marks of Python"))
m2 = int(input("Enter marks of DBMS"))

print(f"Marks of Python {m1} Marks of DBMS {m2} , Total Marks {m1+m2:>10}")



#Print with %
avg = 0.879766656
print(f"{avg : .2%}")





