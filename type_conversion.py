# Type Conversion in Python
# Type conversion is the process of converting a value from one data type to another.
# Python provides several built-in functions for type conversion, such as int(), float(), str(), and bool().
# Example of type conversion
# Converting integer to float
a = 10
b = float(a)
print("Integer to Float:", b)  # Output: 10.0

# Converting float to integer
c = 9.8
d = int(c)
print("Float to Integer:", d)  # Output: 9

# Converting integer to string
e = 25
f = str(e)
print("Integer to String:", f)  # Output: '25'

# Converting string to integer
g = "45"
h = int(g)
print("String to Integer:", h)  # Output: 45

# Converting string to float
i = "3.14"
j = float(i)
print("String to Float:", j)  # Output: 3.14

# Converting integer to boolean
k = 1
l = bool(k)
print("Integer to Boolean:", l)  # Output: Ture

# Converting float to boolean
m = 0.0
n = bool(m)
print("Float to Boolean:", n)  # Output: False

# Converting string to boolean
o = "Hello"
p = bool(o)
print("String to Boolean:", p)  # Output: True

# Note: In Python, non-zero numbers and non-empty strings are considered True, while zero and empty strings are considered False.


#typecasting
#fucitons is int(),float(),str(),bool()
#explicit type conversion---by developer
a=5.67
b= 20
ans1= (int(a+20))
ans2= (float(b+5.33))
ans3= (str(b+45))
ans4= (bool(b))

#implicit type conversion---by python interpreter
x=10
y=5.5
z=x+y
print("Explicit Type Conversion:")
print(ans1)
print(ans2)
print(ans3)
print(ans4)
print("Implicit Type Conversion:")
print(z)
print(type(z))
print(type(ans1))
print(type(ans2))
print(type(ans3))
print(type(ans4))