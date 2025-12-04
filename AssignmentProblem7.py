# Ask the user for temperature in Celsius
celsius_input = input("Enter temperature in Celsius: ")

# Convert string input to float
celsius = float(celsius_input)

# Calculate temperature in Fahrenheit
fahrenheit = (celsius * (9/5)) + 32

# Print the result
print("Temperature in Fahrenheit:", fahrenheit)


'''
✅ Explanation

input() takes the Celsius value as a string

float() converts it to a number

Formula used: F = (C × 9/5) + 32

Then it prints the Fahrenheit value
'''
