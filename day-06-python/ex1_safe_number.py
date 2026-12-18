while True:
    try:
        num = int(input("Enter a whole number: "))
        print(f"You entered: {num}")
        break
    except ValueError:
        print("Invalid input! Please enter numbers only.")
