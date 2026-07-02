"""
Comment above the menu loop explaining it runs until the user exits
Comment above each menu option explaining what user input triggers it
Comment above the try/except block explaining what invalid input it catches
"""

import book
import library

my_library = library.MyCollection()


def show_menu():
    print("\nLibrary Menu:")
    print("1. Add a book")
    print("2. Search for a book")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Display available books")
    print("6. Exit")


def run():
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        try:
            if choice == "1":
                title = input("Enter book title: ")
                author = input("Enter book author: ")
                isbn = input("Enter book ISBN: ")
                new_book = book.Book(title, author, isbn)
                my_library.add_book(new_book)
                print(f"Book '{title}' added to the library.")

            elif choice == "2":
                title = input("Enter book title to search: ")
                found_book = my_library.search_book(title)
                if found_book:
                    print(f"Found: {found_book.title} by {found_book.author}")
                else:
                    print("Book not found.")

            elif choice == "3":
                title = input("Enter book title to borrow: ")
                borrowed_book = my_library.borrow_book(title)
                if borrowed_book:
                    print(f"You have borrowed '{borrowed_book.title}'.")

            elif choice == "4":
                title = input("Enter book title to return: ")
                returned_book = my_library.return_book(title)
                if returned_book:
                    print(f"You have returned '{returned_book.title}'.")

            elif choice == "5":
                print("Available books:")
                my_library.display_availbable()

            elif choice == "6":
                print("Exiting the library system. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except Exception as e:
            print(f"An error occurred: {e}. Please try again.")


if __name__ == "__main__":
    run()
