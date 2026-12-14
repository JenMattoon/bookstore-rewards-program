
# CSU Global Bookstore Rewards Program

while True:
    try:
        books = int(input("How many books did you purchase this month? "))

        if books < 0:
            print("You cannot enter a negative number. Please try again.")
        else:
            break

    except ValueError:
        print("Please enter a valid whole number. Try again.")

# Calculate reward points based on books purchased
if books >= 8:
    points = 60
elif books >= 6:
    points = 30
elif books >= 4:
    points = 15
elif books >= 2:
    points = 5
else:
    points = 0

# Display results
print("\n--- CSU Global Bookstore Rewards ---")
print(f"Books purchased: {books}")
print(f"Total points earned: {points}")
