# Take a decimal number from the user
num = float(input("Enter a decimal number: "))

# Get integer part
integer_part = int(num)

# Get fractional part
fractional_part = num - integer_part

# Print results
print("Integer part:", integer_part)
print("Fractional part:", fractional_part)



'''
Short Explanation

Convert the user input to float to handle decimal values.

int(num) extracts the whole number part.

num - int(num) gives the fractional part.
'''
