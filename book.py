class Book:
    def __init__(self, title, author, year=None):
        self.title = title.strip()
        if not self.title:
            raise ValueError("title cannot be empty")
        self.author = author
        self.year = year
        self.read = False
    def mark_read(self):
        self.read = True
    def describe(self):
        status = "read" if self.read else "unread"
        return f"{self.title} by {self.author} ({status})"
    def __str__(self):
        return self.describe()
    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"
if __name__ == "__main__":
    book = Book(" Dune ", "Frank Herbert", 1965)
    print(book)
    book.mark_read()
    print(book)
    print(repr(book))
    print(book.year)