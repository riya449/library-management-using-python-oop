# Base Class
class Person:
    def __init__(self, id, name):
        self.id = id
        self.name = name


# Student Class (Inheritance from Person)
class Student(Person):
    def __init__(self, id, name):
        super().__init__(id, name)
        self.issued_books = []


# Book Class
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


# Library Class
class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    # Register Student
    def register_student(self, student):
        self.students.append(student)
        print("Student registered successfully")

    # Issue Book
    def issue_book(self, book_id, student_id):
        for book in self.books:
            if book.book_id == book_id and book.available:
                for student in self.students:
                    if student.id == student_id:
                        book.available = False
                        student.issued_books.append(book.title)
                        print("Book issued successfully")
                        return
        print("Book not available")

    # Return Book
    def return_book(self, book_id, student_id):
        for book in self.books:
            if book.book_id == book_id:
                for student in self.students:
                    if student.id == student_id and book.title in student.issued_books:
                        book.available = True
                        student.issued_books.remove(book.title)
                        print("Book returned successfully")
                        return
        print("Invalid return")

    # Show Available Books
    def show_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            if book.available:
                print(book.book_id, "-", book.title, "by", book.author)


# Main Program
library = Library()

while True:
    print("\n1. Add Book")
    print("2. Register Student")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Show Available Books")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        book = Book(id, title, author)
        library.add_book(book)

    elif choice == 2:
        id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        student = Student(id, name)
        library.register_student(student)

    elif choice == 3:
        book_id = int(input("Enter Book ID: "))
        student_id = int(input("Enter Student ID: "))
        library.issue_book(book_id, student_id)

    elif choice == 4:
        book_id = int(input("Enter Book ID: "))
        student_id = int(input("Enter Student ID: "))
        library.return_book(book_id, student_id)

    elif choice == 5:
        library.show_books()

    elif choice == 6:
        print("Thank you!")
        break