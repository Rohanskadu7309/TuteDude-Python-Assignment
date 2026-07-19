# Assignment 3

This assignment focuses on **Python Functions**, **Recursion**, and the **Math Module**.

---

## Task 1: Calculate Factorial Using a Recursive Function

### Objective
Write a Python function that calculates the factorial of a number using **recursion**. The program should also handle negative numbers by displaying an appropriate message.

### Code

```python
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
```

### Sample Output

**Example 1**

```text
Enter a number: 5
Factorial of 5 is: 120
```

**Example 2**

```text
Enter a number: -3
Factorial of -3 is: Factorial is not defined for negative numbers.
```

### Concepts Used

- Functions
- Recursion
- Conditional Statements (`if-elif-else`)
- User Input

---

## Task 2: Using the Math Module

### Objective

Write a Python program that accepts a number from the user and uses the **math** module to calculate:

- Square Root
- Natural Logarithm (log)
- Sine (in radians)

The program should validate the input before calculating the square root and logarithm.

### Code

```python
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
```

### Sample Output

**Example 1**

```text
Enter a number: 25

Square root: 5.0
Logarithm: 3.2188758248682006
Sine: -0.13235175009777303
```

**Example 2**

```text
Enter a number: -9

Square root and logarithm are only defined for positive numbers.
Sine: -0.4121184852417566
```

### Concepts Used

- Python `math` module
- Mathematical functions
- Conditional statements
- User input
- Input validation

---

## Learning Outcomes

After completing this assignment, you will understand how to:

- Create and call functions in Python.
- Implement recursion to solve problems.
- Import and use Python's built-in `math` module.
- Validate user input before performing mathematical operations.
- Write clean and reusable Python programs.