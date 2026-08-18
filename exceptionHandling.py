try:
    value  = 100 / 10
    num = int(input("Please enter a number: "))
    print(num)
except ZeroDivisionError:
    print("Divided by zero")
except ValueError:
    print("Invalid input")