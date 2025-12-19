class Book:
    def __init__(self, title, author, is_available):
        self.title = title
        self.author = author
        self.available = is_available

class Library:
    def __init__(self, books):
        self.books = books if books is not None else []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book {book} added. \n")

    def borrow_book(self, title):
        title = title.lower()
        for book in self.books:
            if book.title.lower() == title:
                if book.available:
                    book.available = False
                    print(f"You borrowed: {book.title}. \n")
                else:
                    print(f"{book.title} is currently not available. \n")
                return

    def return_book(self, title):
        title = title.lower()
        for book in self.books:
            if book.title.lower() == title:
                if book.available:
                    print(f"{title} - not in our system. \n")
                else:
                    print(f"{book.title} returned. \n")
                return

    def display_book(self):
        for book in self.books:
            if book.available:
                print(f"Available - {book.title} by {book.author}")
            else:
                print(f"Unavailable - {book.title} by {book.author}")

# Create books
b1 = Book("1984", "George Orwell", True)
b2 = Book("The Hobbit", "J.R.R. Tolkien", False)
b3 = Book("Dune", "Frank Herbert", True)

# Add them to the library
library = Library([b1, b2, b3])

# List available vs unavailable
library.display_book()

# Borrow a book
library.borrow_book("Dune")


library.display_book()