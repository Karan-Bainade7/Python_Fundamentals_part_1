'''
Take the radius as user input and print the area of the circle.
Use the formula: Area = π * r² (Take π = 3.14).
'''

# Take radius as user input
radius_input = input("Enter the radius of the circle: ")

# Convert string input to float
radius = float(radius_input)

# Calculate area (π = 3.14)
area = 3.14 * radius * radius

# Print the result
print("Area of the circle:", area)
