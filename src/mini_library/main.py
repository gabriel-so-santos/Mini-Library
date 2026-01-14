from .books import Book
from .users import User
from .borrowings import Borrowing

def main():
    print("\n--------------------------------------------------")
    name: str = input("Enter the user name: ")
    title: str = input("\nEnter the book title: ")
    author: str = input("Enter the author name: ")

    user: User = User(name=name)
    book: Book = Book(title=title, author=author)

    print("\n--------------------------------------------------")
    print(f"""
        User Name: {user.name}
        User ID: {user.user_id}

        Book title: {book.title}
        Book Author: {book.author}
        Book ID: {book.book_id}
    """)
    print("--------------------------------------------------\n")

    if not book.is_available:
            raise ValueError("This book book can't be borrowed.")
    else:
        borrow: Borrowing = Borrowing(book=book, user=user)
        book.is_available = False

    print(f"Is the book available? {book.is_available}")
    print(f"Is The borrowing active? {borrow.is_active}")

    borrow.return_book()
    print("\nReturning the book...\n")

    print(f"Is the book available? {book.is_available}")
    print(f"Is The borrowing active? {borrow.is_active}")
    print("\n--------------------------------------------------")

if __name__ == "__main__":
    main()