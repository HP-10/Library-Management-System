import os
from datetime import datetime, timedelta

# Define color constants
ITALIC = "\033[3m"
UNDERLINE = "\033[4m"
REVERSE = "\033[7m"
BOLD = "\033[1m"
RESET = "\033[0m"
GREEN = "\033[92m"  # Success Messages ✅
YELLOW = "\033[93m"  # Warnings ⚠️
RED = "\033[91m"  # Errors 
CYAN = "\033[96m"  # Headers 📚
BLUE = "\033[94m"  # Menu Options 📖
WHITE_BG = "\033[47m"  # White background
CYAN_BG = "\033[46m"  # Cyan background
GREEN_BG = "\033[42m"  # Green background
YELLOW_BG = "\033[43m"  # Yellow background

# Simple color definitions for output
GREEN = "\033[92m"  # Success messages ✅
RED = "\033[91m"  # Error messages 
CYAN = "\033[96m"  # Header text
RESET = "\033[0m"  # Reset color

class Library:
    def __init__(self):
        self.books = []  # List to store books
        self.members = []  # List to store members
        self.transactions = []  # List to store transactions
        self.load_books()  # Load book data from file
        self.load_members()  # Load member data from file
        self.load_transactions()  # Load transaction data from file

    # Simple print header for sections
    def print_header(self, title):
        print("\n" + "=" * 56)
        print(CYAN_BG + CYAN + BOLD + "📚" + title.center(51) + "📚" + RESET)
        print("=" * 56)

    # File handling for books
    def load_books(self):
        if os.path.exists("books.txt"):
            with open("books.txt", "r") as file:
                for line in file:
                    title, author, available = line.strip().split(", ")
                    self.books.append({"title": title, "author": author, "available": available == "True"})
        else:
            print(RED + "Books file not found, no books loaded." + RESET)

    def save_books(self):
        with open("books.txt", "w") as file:
            for book in self.books:
                file.write(f"{book['title']}, {book['author']}, {book['available']}\n")
        print("Books saved to file.")

    # File handling for members
    def load_members(self):
        if os.path.exists("members.txt"):
            with open("members.txt", "r") as file:
                for line in file:
                    user_id, name = line.strip().split(", ")
                    self.members.append({"name": name, "user_id": int(user_id), "borrowed_books": []})
        else:
            print(RED + "Members file not found, no members loaded." + RESET)

    def save_members(self):
        with open("members.txt", "w") as file:
            for member in self.members:
                borrowed_books = ";".join(member["borrowed_books"])
                file.write(f"{member['user_id']}, {member['name']}, {borrowed_books}\n")

    # File handling for transactions
    def load_transactions(self):
        if os.path.exists("transactions.txt"):
            with open("transactions.txt", "r") as file:
                for line in file:
                    transaction_type, member_id, book_title, date, due_date = line.strip().split(", ")
                    self.transactions.append({
                        "type": transaction_type,
                        "member_id": int(member_id),
                        "book_title": book_title,
                        "date": date,
                        "due_date": due_date
                    })
        else:
            print(RED + "Transactions file not found, no transactions loaded." + RESET)

    # File handling for transactions
    def save_transactions(self):
        with open("transactions.txt", "w") as file:
            for transaction in self.transactions:
                # Handle the possibility of a missing due_date for return transactions
                due_date = transaction.get('due_date', 'N/A')
                file.write(f"{transaction['type']}, {transaction['member_id']}, {transaction['book_title']}, {transaction['date']}, {due_date}\n")
        print("Transactions saved to file.")


    # Core methods for library operations
    def add_book(self):
        self.print_header("ADD BOOK")
        title = input("Enter book title: ").strip().title()
        author = input("Enter author name: ").strip().title()
        
        book = {"title": title, "author": author, "available": True}
        self.books.append(book)
        self.save_books()  # Save books after addition
        print(GREEN + "\nBook added successfully!" + RESET)

    def remove_book(self):
        self.print_header("REMOVE BOOK")
        title = input("Enter book title to remove: ").strip().title()

        for book in self.books:
            if book["title"] == title:
                self.books.remove(book)
                self.save_books()  # Save books after removal
                print(GREEN + "\nBook removed successfully!" + RESET)
                return
        print(RED + "\nBook not found!" + RESET)

    def display_books(self):
        self.print_header("DISPLAY BOOK")
        
        if not self.books:
            print(RED + "\nNo books available in the library!" + RESET)
        else:
            print("\nLibrary Books:")
            for book in self.books:
                status = "Available" if book["available"] else "Not Available"
                print(BLUE + f"Title: {book['title']}, Author: {book['author']}, Status: {status}" + RESET)

    # Adding a member with an auto-generated ID
    def add_member(self):
        self.print_header("ADD MEMBER")
    
        # Automatically generate member ID based on the existing members
        if self.members:
            last_id = max(member["user_id"] for member in self.members)
            new_id = last_id + 1
        else:
            new_id = 1  # If no members exist, start with ID 1
        
        name = input("Enter member name: ").strip().title()
        
        member = {"user_id": new_id, "name": name, "borrowed_books": set()}
        self.members.append(member)
        self.save_members()  # Save members after addition
        print(GREEN + f"\nMember added successfully with ID {new_id}!" + RESET)


    def remove_member(self):
        self.print_header("REMOVE MEMBER")
        
        user_id = input("Enter member ID to remove: ").strip()

        if not user_id.isdigit():
            print(RED + "\nInvalid ID! Must be numeric." + RESET)
            return
        
        for member in self.members:
            if member["user_id"] == int(user_id):
                self.members.remove(member)
                self.save_members()  # Save members after removal
                print(GREEN + "\nMember removed successfully!" + RESET)
                return
        print(RED + "\nMember ID not found!" + RESET)

    def display_members(self):
        self.print_header("DISPLAY MEMBERS")
        
        if not self.members:
            print(RED + "\nNo members registered!" + RESET)
        else:
            print("\nLibrary Members:")
            for member in self.members:
                print(BLUE + f"Member: ID: {member['user_id']}, {member['name']} Borrowed Books: {list(member['borrowed_books'])}" + RESET)

    def issue_book(self):
        self.print_header("ISSUE BOOK")
        
        member_id = input("Enter member ID: ").strip()
        title = input("Enter book title to issue: ").strip().title()

        member = next((m for m in self.members if m["user_id"] == int(member_id)), None)
        if not member:
            print(RED + "\nMember not found!" + RESET)
            return

        book = next((b for b in self.books if b["title"] == title), None)
        if not book:
            print(RED + "\nBook not found!" + RESET)
            return
        
        if not book["available"]:
            print(RED + "\nBook is not available!" + RESET)
            return
        
        book["available"] = False
        member["borrowed_books"].add(title)

        # Log transaction with due date (14 days from now)
        due_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        transaction = {
            "type": "issue",
            "member_id": member["user_id"],
            "book_title": book["title"],
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "due_date": due_date
        }
        self.transactions.append(transaction)
        self.save_books()  # Save books after issuing
        self.save_transactions()  # Save transactions after issue
        print(GREEN + f"\nBook '{book['title']}' issued to member '{member['name']}' successfully! Due date: {due_date}" + RESET)

    def return_book(self):
        self.print_header("RETURN BOOK")
        
        member_id = input("Enter member ID: ").strip()
        title = input("Enter book title to return: ").strip().title()
    
        member = next((m for m in self.members if m["user_id"] == int(member_id)), None)
        if not member:
            print(RED + "\nMember not found!" + RESET)
            return
        
        if title not in member["borrowed_books"]:
            print(RED + "\nThis book is not borrowed by the member!" + RESET)
            return
        
        book = next((b for b in self.books if b["title"] == title), None)
        if not book:
            print(RED + "\nBook not found!" + RESET)
            return
        
        book["available"] = True
        member["borrowed_books"].remove(title)
    
        # Log return transaction without a due date
        transaction = {
            "type": "return",
            "member_id": member["user_id"],
            "book_title": book["title"],
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.transactions.append(transaction)
        self.save_books()  # Save books after return
        self.save_transactions()  # Save transactions after return
        print(GREEN + f"\nBook '{book['title']}' returned by member '{member['name']}' successfully!" + RESET)


    def display_transactions(self):
        self.print_header("DISPLAY TRANSACTIONS")
        
        if not self.transactions:
            print(RED + "\nNo transactions recorded!" + RESET)
        else:
            print("\nTransaction History:")
            for transaction in self.transactions:
                due_date = transaction.get("due_date", "N/A")
                print(f"Transaction: {transaction['type'].capitalize()} | Member ID: {transaction['member_id']} | Book: {transaction['book_title']} | Date: {transaction['date']} | Due Date: {due_date}")

def library_menu():
    library = Library()
    
    while True:
        print("\n" + "=" * 56)
        print(CYAN_BG + BOLD + "📚 LIBRARY MANAGEMENT SYSTEM 📚".center(53) + RESET)
        print("=" * 56)

        print(BLUE + WHITE_BG + "\t1️ Add Book                     ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t2️ Remove Book                  ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t3️ Display Books                ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t4️ Add Member                   ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t5️ Remove Member                ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t6️ Display Members              ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t7️ Issue Book                   ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t8️ Return Book                  ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t9️ Display Transactions         ".center(50) + RESET)
        print(BLUE + WHITE_BG + "\t10 Exit                        ".center(50) + RESET)
        
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.remove_book()
        elif choice == "3":
            library.display_books()
        elif choice == "4":
            library.add_member()
        elif choice == "5":
            library.remove_member()
        elif choice == "6":
            library.display_members()
        elif choice == "7":
            library.issue_book()
        elif choice == "8":
            library.return_book()
        elif choice == "9":
            library.display_transactions()
        elif choice == "10":
            print(BOLD + BLUE + "Exiting the System...!!!" +RESET)
            break
        else:
            print(RED + "\nInvalid choice! Please enter a valid option." + RESET)

# Start the library menu
library_menu()