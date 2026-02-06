
'''
s1=input("Enter any string")
print ("Length of the string:" , len(s1))
print ("UpperCase of the string :", s1.upper ())
print ("LowerCase of the string :", s1.lower ())

'''
#========================
'''
s1="     Python    "
print ("Length of the string:" , len(s1))
print ("UpperCase of the string :", s1.upper ())
print ("LowerCase of the string :", s1.lower ())
'''
#============================
'''
s1="     Python    "
s1=s1.strip()
print ("Length of the string:" , len(s1))
'''
#============================
'''
s1="     Python    "
s1=s1.rstrip()       # remove blank from the right side
print ("Length of the string:" , len(s1))
'''
#============================

s2="Good Morning"
s2=s2.replace ("Morn", "Even")
print (s2)
print(s2.index("Even"))     # returnd 5
#print(s2.index("Hello"))     # returns error since no "Hello"

print (s2.find("Even"))       # returns 5
print (s2.find("Hello"))      # returns -1 (there is no Hello, NO errors)

#============================


