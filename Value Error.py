try:
    N=int(input("Enter a number: "))
    print("You entered:", N)
except ValueError as e:
    print("Invalid input. Please enter a valid integer.")
    print("Error details:", e)