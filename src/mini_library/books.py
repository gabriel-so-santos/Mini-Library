import uuid

class Book:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
        self.book_id = str(uuid.uuid4())
        self.is_available = True