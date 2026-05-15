# If the value is divided by two, then it will run an infinite loop of the bye.
valid = False
while not valid:
    try:
        N = int(input("Enter a number: "))
        valid = True
        while N % 2 == 0:
            print("Bye")
        valid = True 
    except ValueError as e:
        print("Invalid input. Please enter a valid integer.")
        print("Error details:", e)
