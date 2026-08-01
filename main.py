# ============================
# Library Management System
# ============================

# -------- Book Class --------

class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def show(self):
        print("Title :", self.title)
        print("Author:", self.author)
        print("ISBN  :", self.isbn)

        if self.available:
            print("Status: Available")
        else:
            print("Status: Borrowed")


# -------- Academic Book --------

class AcademicBook(Book):

    def __init__(self, title, author, isbn, course):
        super().__init__(title, author, isbn)
        self.course = course

    def show(self):
        super().show()
        print("Course:", self.course)


# -------- Library --------

books = []

books.append(Book("Python Basics", "Ali", "111"))
books.append(Book("The Alchemist", "Paulo", "222"))
books.append(AcademicBook("Data Structures", "Ahmed", "333", "Computer Science"))


# -------- Main Program --------

while True:

    print("\n===== Library Menu =====")
    print("1. Show Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Add Book")
    print("5. Exit")

    choice = input("Enter Choice: ")

    # Show Books
    if choice == "1":

        for book in books:
            book.show()
            print("----------------------")

    # Borrow Book
    elif choice == "2":

        isbn = input("Enter ISBN: ")

        found = False

        for book in books:

            if book.isbn == isbn:

                found = True

                if book.available:
                    book.available = False
                    print("Book Borrowed Successfully.")
                else:
                    print("Book Already Borrowed.")

        if found == False:
            print("Book Not Found.")

    # Return Book
    elif choice == "3":

        isbn = input("Enter ISBN: ")

        found = False

        for book in books:

            if book.isbn == isbn:

                found = True

                if book.available == False:
                    book.available = True
                    print("Book Returned Successfully.")
                else:
                    print("Book Already Available.")

        if found == False:
            print("Book Not Found.")

    # Add Book
    elif choice == "4":

        print("1. Normal Book")
        print("2. Academic Book")

        t = input("Choose Type: ")

        title = input("Title : ")
        author = input("Author: ")
        isbn = input("ISBN  : ")

        if t == "1":

            books.append(Book(title, author, isbn))

        elif t == "2":

            course = input("Course: ")

            books.append(AcademicBook(title, author, isbn, course))

        else:
            print("Invalid Choice.")
            continue

        print("Book Added Successfully.")

    # Exit
    elif choice == "5":

        print("Thank You!")
        break

    else:
        print("Invalid Choice.")