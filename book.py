class Book:
    def __init__(self, title, author, isbn):
        # Store the book title passed in from main.py
        self.title = title
        # Store the author name passed in from main.py
        self.author = author
        # Store the ISBN passed in from main.py
        self.isbn = isbn
        # Every new book starts as available for borrowing
        self.availability = True


class Ebook(Book):
    def __init__(self, title, author, isbn, file_size, download_link):
        # Call the parent constructor to set title, author, isbn, availability
        super().__init__(title, author, isbn)
        # Extra attribute specific to Ebook: size of the file
        self.file_size = file_size
        # Extra attribute specific to Ebook: where to download it
        self.download_link = download_link
