
name = input("What is your name? ")
age = int(input("What is your age? "))

if age >= 18:
    print(f"Hi {name}, you can vote.")
else:
    print(f"Hi {name}, you need to wait {18 - age} more years.")