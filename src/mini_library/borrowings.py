from .books import Book
from .users import User

class Borrowing:
    def __init__(self, book: Book, user: User):
        self.book = book
        self.user = user
        self.is_active = True

    def return_book(self) -> None:
        self.is_active = False
        self.book.is_available  = True