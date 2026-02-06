'''
while condition :
    statements
'''


'''
no = 1
while no<=10:
    print(no)
    no=no+1
'''


'''
# Print numbers in reverse: 100, 99, 98, ... 1
no = 100
while no>=1:
    print(no, end=" ")    # 'end' prints numbers in 1 line instead of each number in a new line
    no=no-1
'''


'''
# Use 'chr' build-in function
no = 97
while no<=122:     # For lower case a, b, c, ... z
    # ASCII or UNICODE characters  97 a   98 b   99 c   122 z
    print(chr(no), end=" ")  # chr is a bulit in function which print the character of that number
    no = no + 1
'''


'''
no = 65
while no<=90:      # For lower case A, B, C, ... Z
    # ASCII or UNICODE characters  65 A  66 B  67 C      90 Z
    print(chr(no), end=" ")  # chr is a bulit in function which print the character of that number
    no = no + 1
'''


no = 0
while no<=255:       # For all ASCII characters
    print(no, chr(no))
    no = no + 1
    

