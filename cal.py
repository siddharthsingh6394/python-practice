print("Press 1 for add")
print("Press 2 for sub")
print("Press 3 for mul")
print("Press 4 for div")

choice = int(input("Enter your choice: "))

n = int(input("Enter first number: "))

n2 = int(input("Enter second number: "))

match choice:
    case 1:
        print("Result:", n + n2)

    case 2:
        print("Result:", n - n2)

    case 3:
        print("Result:", n * n2)

    case 4:
        if n2 != 0:
            print("Result:", n / n2)
        else:
            print("Cannot divide by zero")

    case _:
        print("Invalid choice")