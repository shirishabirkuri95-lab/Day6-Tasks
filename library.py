class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book.title}")

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and book.is_available:
                book.is_available = False
                print(f"Borrowed: {book.title}")
                return
        print("Book not available")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.is_available = True
                print(f"Returned: {book.title}")

lib = Library()
lib.add_book(Book("Python Basics", "Shirisha", "123"))
lib.borrow_book("123")
lib.return_book("123")
