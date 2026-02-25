# Simple Calculator
# Objective: Write A Program That Performs Basic Arithmetic Operations:

Number1 = int(input("Enter First Number:"))
Number2 = int(input("Enter Second Number:"))
operator = input("Enter Operator(+,-,*,/): ")

if operator == "+":
    print("Result:", Number1 + Number2)
elif operator == "-":
    print("Result:", Number1 - Number2)
elif operator == "*":
    print("Result:", Number1 * Number2)
elif operator == "/":
    print("Result:", Number1 / Number2)
