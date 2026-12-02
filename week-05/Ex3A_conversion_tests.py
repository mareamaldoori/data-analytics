# Description: this script tests various numeric
#              conversion techniques
# Authour: Maream Aldoori
# Class: Data Analytics


a = " 101.1 "
b = '55'
c = "402 Stevens"
d = 'Number 5 '

#a_float = float(a)
b_int = int(b)
#c = str(c)
#d = str(d)

#print(a_float, type(a_float))
#print(b, type(b))
print(c, type(c))
print(d, type(d))

#5C convert a to float then to integer
a_new = int(float(a)) # Converts to 101

#5d: Use slicing to extract numbers
a_slice = a[2:7] # Extracts "101.1" as a string
b_slice = int(b[0:2]) # Extracts 55
c_slice = int(c[0:3]) # Extracts 402
d_slice = int(d[7:8]) # Extracts 5

#Print original variables and their types
#print(a, type(a))
#print(b, type(b))
#print(c, type(c))
#print(d, type(d))

#Print new variables and their types
#print(b_int, type(b_int))
#print(a_float, type(a_float))
#print(b_float, type(b_float))
#print(a_new, type(a_new))
#print(a_slice, type(a_slice))
#print(b_slice, type(b_slice))
#print(c_slice, type(c_slice))
#print(d_slice, type(d_slice))

#5e: Remove leading and trailing spaces
#print(a.strip())
#print(d.strip())