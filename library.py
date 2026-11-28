
# Library Book Borrowing and Return Tracker

total = int(input("Total books: "))  # Get total books
issued = int(input("Issued books: "))  # Get issued books
available = total - issued  # Calculate available books
i = r = 0  # Count transactions
while True:  # Repeat the menu
    print("\n1.Issue 2.Return 3.Check 4.Exit")
    ch = int(input("Enter choice: "))  # Get user choice
    if ch == 1:  # Issue a book
        if available > 0:
            available -= 1  # Decrease available books
            issued += 1  # Increase issued books
            i += 1  # Count issue
            print("Book issued")
        else:
            print("No books available")
        elif ch == 2:  # Return a book
        if issued > 0:
            issued -= 1  # Decrease issued books
            available += 1  # Increase available books
            r += 1  # Count return
            print("Book returned")
        else:
            print("No books issued")
    elif ch == 3:  # Check book details
        print("Total:", total)
        print("Issued:", issued)
        print("Available:", available)

    elif ch == 4:  # Exit the program
        print("Final Report")
        print("Total:", total)
        print("Issued:", issued)
        print("Available:", available)
        print("Issue count:", i)
        print("Return count:", r)
        break  # Stop the loop
    else:
        print("Invalid choice")

    
