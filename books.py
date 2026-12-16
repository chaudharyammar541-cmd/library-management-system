"""In-memory book store. Replaced by a database in the API version."""

books = []


def add_book(title, book_id):
    book = {"id": book_id, "title": title}
    books.append(book)
    return book


def list_books():
    return books


def find_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


def update_book(book_id, new_title):
    book = find_book(book_id)
    if book is None:
        return False
    book["title"] = new_title
    return True


def delete_book(book_id):
    book = find_book(book_id)
    if book is None:
        return False
    books.remove(book)
    return True


if __name__ == "__main__":
    add_book("Clean Code", 1)
    add_book("Python Basics", 2)
    add_book("Atomic Habits", 3)
    print(list_books())
    print(find_book(2))
    print(update_book(2, "Python Basics - Updated"))
    print(delete_book(1))
    print(list_books())
