from database import DatabaseManager

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.db = DatabaseManager()

    def save(self):
        query = "INSERT INTO books (title, author, isbn) VALUES (?, ?, ?)"
        self.db.execute_query(query, (self.title, self.author, self.isbn))
        self.db.disconnect()

    @staticmethod
    def get_all_books():
        db = DatabaseManager()
        return db.fetch_all("SELECT * FROM books")

    @staticmethod
    def find_by_isbn(isbn):
        db = DatabaseManager()
        return db.fetch_one("SELECT * FROM books WHERE isbn = ?", (isbn,))

    @staticmethod
    def issue_book(book_id, user_id):
        db = DatabaseManager()
        # Check if already issued
        book = db.fetch_one("SELECT is_issued FROM books WHERE id = ?", (book_id,))
        if book and book[0]:
            return False, "Book already issued."
        
        query = "UPDATE books SET is_issued = 1, issued_to = ? WHERE id = ?"
        db.execute_query(query, (user_id, book_id))
        db.disconnect()
        return True, "Book issued successfully."

    @staticmethod
    def return_book(book_id):
        db = DatabaseManager()
        query = "UPDATE books SET is_issued = 0, issued_to = NULL WHERE id = ?"
        db.execute_query(query, (book_id,))
        db.disconnect()
        return True, "Book returned successfully."

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.db = DatabaseManager()

    def save(self):
        query = "INSERT INTO users (name, email) VALUES (?, ?)"
        self.db.execute_query(query, (self.name, self.email))
        self.db.disconnect()

    @staticmethod
    def get_all_users():
        db = DatabaseManager()
        return db.fetch_all("SELECT * FROM users")
