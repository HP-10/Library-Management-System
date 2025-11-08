# Library Management System

library = []  # List to store books

def add_book():
    #Function to add a book to the library
    book_name = input("Enter book name: ").strip()
    author_name = input("Enter author name: ").strip()
    library.append({"Book": book_name, "Author": author_name})
    print(f"Book '{book_name}' by {author_name} added successfully!\n")

def search_book():
    #Function to search for a book by title or author
    search_term = input("Enter book name or author to search: ").strip().lower()
    found_books = [book for book in library if search_term in book["Book"].lower() or search_term in book["Author"].lower()]
    
    if found_books:
        print("\nBooks found:")
        for book in found_books:
            print(f"- {book['Book']} by {book['Author']}")
    else:
        print("No matching books found.\n")

def display_books():
    #Function to display all books in the library
    if library:
        print("\nLibrary Collection:")
        for book in library:
            print(f"- {book['Book']} by {book['Author']}")
    else:
        print("The library is empty.\n")

def main():
    #Main function to run the Library Management System
    while True:
        print("\n Library Management System")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Display All Books")
        print("4. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            add_book()
        elif choice == "2":
            search_book()
        elif choice == "3":
            display_books()
        elif choice == "4":
            print("Exiting the Library Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.\n")

# Run the program (without if condition)
main()
