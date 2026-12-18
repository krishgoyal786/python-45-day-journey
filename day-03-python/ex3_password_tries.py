
attempts = 1
logged_in = False

while attempts <= 3:
    password = input("Enter password: ")
    if password == "python123":
        print("Access granted!")
        logged_in = True
        break
    else:
        print("Wrong password, try again.")
    attempts = attempts + 1

if logged_in == False:
    print("Account locked.")