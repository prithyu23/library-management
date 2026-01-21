from models import Book, User
import sys

def print_menu():
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Add User")
    print("3. View All Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

def add_book():
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    isbn = input("Enter ISBN: ")
    book = Book(title, author, isbn)
    book.save()
    print("Book added successfully!")

def add_user():
    name = input("Enter User Name: ")
    email = input("Enter User Email: ")
    user = User(name, email)
    user.save()
    print("User added successfully!")

def view_books():
    books = Book.get_all_books()
    print("\nID | Title | Author | ISBN | Status")
    for b in books:
        status = "Issued" if b[4] else "Available"
        print(f"{b[0]} | {b[1]} | {b[2]} | {b[3]} | {status}")

def issue_book():
    try:
        book_id = int(input("Enter Book ID to issue: "))
        user_id = int(input("Enter User ID to issue to: "))
        success, message = Book.issue_book(book_id, user_id)
        print(message)
    except ValueError:
        print("Invalid input. IDs must be numbers.")

def return_book():
    try:
        book_id = int(input("Enter Book ID to return: "))
        success, message = Book.return_book(book_id)
        print(message)
    except ValueError:
        print("Invalid input.")

def main():
    while True:
        print_menu()
        choice = input("Enter Choice: ")
        
        if choice == '1':
            add_book()
        elif choice == '2':
            add_user()
        elif choice == '3':
            view_books()
        elif choice == '4':
            issue_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
