class Book:
    def __init__(self, title, quantity):
        self.title = title
        self.quantity = quantity
        
    def is_available(self):
        return self.quantity > 0
        
    def borrow_book(self):
        if self.is_available():
            self.quantity -= 1
            return True
        return False

    def return_book(self):
        self.quantity += 1
        print("Book is returned")

class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book_user(self, book):
        if book.borrow_book():
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed {book.title}")
        else:
            print(f"{book.title} is not available")

    def return_book_user(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.return_book()
            print(f"{self.name} returned {book.title}")
        else:
            print(f"{self.name} cannot return {book.title} (not borrowed)")


book1 = Book("Python Basics", 2)
user1 = User("Hadia")

user1.borrow_book_user(book1)
user1.borrow_book_user(book1)
user1.borrow_book_user(book1)

user1.return_book_user(book1)
user1.return_book_user(book1)
user1.return_book_user(book1)