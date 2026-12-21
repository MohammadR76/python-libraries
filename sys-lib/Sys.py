import sys

if len(sys.argv) != 4:
    print("Usage: python Sys.py num1 operator num2")
    print("Example: python Sys.py 10 + 5")
    sys.exit(1)

num1 = float(sys.argv[1])
num2 = float(sys.argv[3])
operator = sys.argv[2]

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num1 == 0:
        print("Error: division by zero")
        sys.exit(1)
    result = num1 / num2
else:
    print("Invalid Operator")
    sys.exit(1)

print(f"Result : {result}")
sys.exit(0)
