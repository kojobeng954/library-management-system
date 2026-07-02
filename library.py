import book


class MyCollection:
    def __init__(self):
        self.items = []

    def add_book(self, item):
        self.items.append(item)
        return self

    def search_book(self, item):
        for book_item in self.items:
            if book_item.title.lower() == item.lower():
                return book_item
        return None

    def borrow_book(self, item):
        found = self.search_book(item)
        if found is None:
            print("Book is borrowed.")
            return None
        found.availability = False
        return found

    def return_book(self, item):
        found = self.search_book(item)
        if found is None:
            print("Book not found")
            return None
        found.availability = True
        return found

    def display_availbable(self):
        for book_item in self.items:
            if book_item.availability:
                print(f"{book_item.title} - {book_item.author}")
