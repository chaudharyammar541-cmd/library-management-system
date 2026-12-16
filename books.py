# Library Management System - first small working code
# This file keeps a simple list of books in memory.
# It can add a book, show the list, find one book by ID,
# update a book title, and delete a book.

books = []


def add_book(title, book_id):
    # Add one book to the list.
    # title is the book name, book_id is its ID number.
    book = {"id": book_id, "title": title}
    books.append(book)
    return book


def list_books():
    # Show all books in the list.
    return books


def find_book(book_id):
    # Find one book by its ID number.
    # Look through the list, one book at a time.
    # If the ID matches, give back that book.
    # If no book matches, give back None, which means "not found".
    for book in books:
        if book["id"] == book_id:
            return book
    return None


def update_book(book_id, new_title):
    # Change the title of the book with this ID.
    # Return True if the book was found and updated.
    # Return False if no book has this ID.
    for book in books:
        if book["id"] == book_id:
            book["title"] = new_title
            return True
    return False


def delete_book(book_id):
    # Remove the book with this ID from the list.
    # Return True if the book was found and deleted.
    # Return False if no book has this ID.
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return True
    return False


if __name__ == "__main__":
    # Example: add two books, show the list, find one by ID,
    # update its title, delete the other book, then show the list again.
    add_book("Clean Code", 1)
    add_book("Python Basics", 2)
    add_book("Atomic Habits", 3)
    print(list_books())
    print(find_book(2))
    print(update_book(2, "Python Basics - Updated"))
    print(delete_book(1))
    print(list_books())
