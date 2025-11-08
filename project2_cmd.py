
#Sample data structures for books and members
books = []
#members = []

#Function to add a book
def add_book(title, author):
    books.append({"title": title, "author": author})

#Function to display all books
def display_books():
    if books:
        print("\nBooks in the Library:")
        for book in books:
            print(f"Title: {book['title']}, Author: {book['author']}")
    else:
        print("No books in the library.")

#Function to search for a book by title or author
def search_book():
    search_term = input("Enter book name or author to search: ").strip().lower()
    found_books = [book for book in books if search_term in book["title"].lower() or search_term in book["author"].lower()]
    
    if found_books:
        print("\nBooks found:")
        for book in found_books:
            print(f"- {book['title']} by {book['author']}")
    else:
        print("No matching books found.\n")


#Function to add a member
"""def add_member(name):
    members.append({"name": name, "books_issued": []})

#Function to display all members
def display_members():
    if members:
        print("\nLibrary Members:")
        for member in members:
            print(f"Member: {member['name']}, Books Issued: {len(member['books_issued'])}")
    else:
        print("No members in the library.")

#Function to issue a book to a member
def issue_book(member_name, book_title):
    member = next((m for m in members if m['name'] == member_name), None)
    book = next((b for b in books if b['title'] == book_title), None)
    
    if member and book:
        member['books_issued'].append(book)
        print(f"{book_title} has been issued to {member_name}.")
    else:
        print(f"Error: Member or Book not found.")

#Function to return a book from a member
def return_book(member_name, book_title):
    member = next((m for m in members if m['name'] == member_name), None)
    
    if member:
        book = next((b for b in member['books_issued'] if b['title'] == book_title), None)
        if book:
            member['books_issued'].remove(book)
            print(f"{book_title} has been returned by {member_name}.")
        else:
            print(f"{book_title} is not issued to {member_name}.")
    else:
        print(f"Error: Member {member_name} not found.")
"""
#Main function for interaction
def main():
    while True:
        print("\nLibrary Menu:")
        print("1. Add Book")
        print("2. Display Books")
        """print("3. Add Member")
        print("4. Display Members")
        print("5. Issue Book")
        print("6. Return Book")"""
        print("3. Search Book")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            add_book(title, author)
            print(f"Book '{title}' by {author} added successfully.")
        
        elif choice == "2":
            display_books()

        elif choice =="3":
            search_book()

        elif choice == "4":
            print("Exiting the system.")
            break
        
        else:
            print("Invalid choice. Please try again.")
        
        """elif choice == "3":
            name = input("Enter member name: ")
            add_member(name)
            print(f"Member '{name}' added successfully.")
        
        elif choice == "4":
            display_members()
        
        elif choice == "5":
            member_name = input("Enter member name: ")
            book_title = input("Enter book title to issue: ")
            issue_book(member_name, book_title)
        
        elif choice == "6":
            member_name = input("Enter member name: ")
            book_title = input("Enter book title to return: ")
            return_book(member_name, book_title)"""
        

#Running the program
main()