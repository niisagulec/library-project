# book.py

class Book:
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn
        }

    @staticmethod
    def from_dict(data: dict):
        return Book(
            title=data.get("title", ""),
            author=data.get("author", ""),
            isbn=data.get("isbn", "")
        )
