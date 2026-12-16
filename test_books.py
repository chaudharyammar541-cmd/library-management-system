# Simple tests for the Library Management System.
# Run with: python -m unittest test_books.py

import unittest

import books


class TestBooks(unittest.TestCase):
    def setUp(self):
        # Start every test with an empty book list.
        books.books.clear()

    def test_add_and_list_books(self):
        books.add_book("Clean Code", 1)
        books.add_book("Python Basics", 2)

        self.assertEqual(
            books.list_books(),
            [
                {"id": 1, "title": "Clean Code"},
                {"id": 2, "title": "Python Basics"},
            ],
        )

    def test_find_book(self):
        books.add_book("Clean Code", 1)

        self.assertEqual(books.find_book(1), {"id": 1, "title": "Clean Code"})
        self.assertIsNone(books.find_book(99))

    def test_update_book(self):
        books.add_book("Python Basics", 2)

        self.assertTrue(books.update_book(2, "Python Basics - Updated"))
        self.assertEqual(books.find_book(2)["title"], "Python Basics - Updated")
        self.assertFalse(books.update_book(99, "Missing Book"))

    def test_delete_book(self):
        books.add_book("Clean Code", 1)
        books.add_book("Python Basics", 2)

        self.assertTrue(books.delete_book(1))
        self.assertEqual(books.list_books(), [{"id": 2, "title": "Python Basics"}])
        self.assertFalse(books.delete_book(99))


if __name__ == "__main__":
    unittest.main()
