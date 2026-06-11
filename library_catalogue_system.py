class Book:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
        self.is_available = True  # Status attribute

    def check_out(self):
        """Changes the book status to unavailable if it is currently available."""
        if self.is_available:
            self.is_available = False
            print(f"'{self.title}' has been successfully checked out.")
        else:
            print(f"Sorry, '{self.title}' is currently unavailable.")

    def return_book(self):
        """Changes the book status back to available."""
        if not self.is_available:
            self.is_available = True
            print(f"'{self.title}' has been successfully returned.")
        else:
            print(f"'{self.title}' was already in the library.")
class Catalogue:
    def __init__(self):
        self.books = []  # Holds the catalogue list

    def add_book(self, title: str, author: str):
        """Allows users to create and add a new book to the catalogue."""
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f"Added '{title}' by {author} to the catalogue.") 
 # Create the catalogue
library = Catalogue()

# User adds new books
library.add_book("Nerdy Nummies", "Rosanna Pansino")
library.add_book("The Glass Castle", "Jeannette walls")

# Access a book directly from the catalogue list to test methods
first_book = library.books[0]

# Check out the book
first_book.check_out()  # Updates status to False

# Attempt to check out the same book again
first_book.check_out()  # Notifies user it is unavailable

# Return the book
first_book.return_book()  # Updates status back to True                  