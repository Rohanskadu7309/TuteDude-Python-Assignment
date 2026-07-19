# Task 1:

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Take input from the user
num = int(input("Enter a number: "))

# Call the function and print the result
print(f"Factorial of {num} is: {factorial(num)}")