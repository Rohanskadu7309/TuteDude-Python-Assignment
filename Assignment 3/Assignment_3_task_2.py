# Task 2:
import math

# Take input from the user
num = float(input("Enter a number: "))

# Check for valid input for square root and logarithm
if num > 0:
    print("Square root:", math.sqrt(num))
    print("Logarithm:", math.log(num))
else:
    print("Square root and logarithm are only defined for positive numbers.")

# Sine can be calculated for any number (in radians)
print("Sine:", math.sin(num))