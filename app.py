# Library Management System (Full Version)

books = []


# Availability check
def check_status(quantity):

    if quantity > 0:
        return "Available"
    else:
        return "Out of Stock"


# Add book
def add_book(title, author, quantity):

    status = check_status(quantity)

    books.append({
        "title": title,
        "author": author,
        "quantity": quantity,
        "status": status
    })

    print(f"Book '{title}' added successfully!")


# View all books
def view_books():

    print("\n===== Library Records =====")

    if not books:
        print("No books available.")

    else:
        for b in books:
            print(f"Title: {b['title']}, Author: {b['author']}, Quantity: {b['quantity']}, Status: {b['status']}")


# Search book
def search_book(title):

    for b in books:

        if b["title"].lower() == title.lower():

            print(f"Found → Title: {b['title']}, Author: {b['author']}, Quantity: {b['quantity']}, Status: {b['status']}")
            return

    print("Book not found.")


# Delete book
def delete_book(title):

    global books

    for b in books:

        if b["title"].lower() == title.lower():

            books.remove(b)

            print(f"Book '{title}' deleted successfully!")
            return

    print("Book not found.")


# Update quantity
def update_quantity(title, new_quantity):

    for b in books:

        if b["title"].lower() == title.lower():

            b["quantity"] = new_quantity
            b["status"] = check_status(new_quantity)

            print(f"Book '{title}' updated successfully!")
            return

    print("Book not found.")


# Analysis (Total Books & Available Books)
def analyze_library():

    if not books:
        print("No data to analyze.")
        return

    total_books = len(books)
    available = 0

    for b in books:

        if b["status"] == "Available":
            available += 1

    print("\n===== Library Analysis =====")
    print(f"Total Books: {total_books}")
    print(f"Available Books: {available}")


# Demo execution (for CI pipeline)

print("===== Library Management System =====")

add_book("Python Basics", "John", 5)
add_book("AI Fundamentals", "David", 0)
add_book("Cloud Computing", "Smith", 3)

view_books()

search_book("Python Basics")

update_quantity("AI Fundamentals", 4)

delete_book("Cloud Computing")

view_books()

analyze_library()

print("\nCI Pipeline Build Successful ✅")