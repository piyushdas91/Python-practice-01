def calculator(num1, operator, num2):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        return num1 / num2
    elif operator == '^':
        return num1 ** num2
    else:
        return -1


num1= float(input("enter first number: "))
operator = input("enter operator: ")
num2= float(input("enter second number: "))

result = calculator(num1, operator, num2)

if result == -1:
    print('Invalid operator')
print(result)