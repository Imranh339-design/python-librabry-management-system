#==========================================
# TITLE: Library Management System using OOP
# ==========================================

class Person:
    """Parent Class representing a general person."""
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name\t: {self.name}")
        print(f"Age\t: {self.age}")


class Book:
    """Class representing a book with encapsulation for availability."""
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        # Private attribute for encapsulation
        self._available = True 

    # Getter for available
    @property
    def available(self) -> bool:
        return self._available

    # Setter for available
    @available.setter
    def available(self, status: bool):
        if isinstance(status, bool):
            self._available = status

    def display_book(self):
        status = "Available" if self._available else "Borrowed"
        print(f"ISBN: {self.isbn}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")


class Member(Person):
    """Child Class representing a library member."""
    def __init__(self, name: str, age: int, member_id: str):
        super().__init__(name, age)
        self.member_id = member_id
        self.borrowed_books = []  # Stores Book objects

    def borrow_book(self, book: Book):
        # A member cannot borrow the same book twice (though availability check usually covers this)
        if book in self.borrowed_books:
            print("You have already borrowed this book.")
            return False
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book: Book):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            return True
        return False

    # Overriding display_info
    def display_info(self):
        print(f"Member ID\t: {self.member_id}")
        print(f"Name\t\t: {self.name}")
        print(f"Age\t\t: {self.age}")
        print(f"Borrowed Books : {len(self.borrowed_books)}")


class Library:
    """Library class demonstrating Composition (contains Books and Members)."""
    def __init__(self):
        self.books = {}    # Key: ISBN, Value: Book object
        self.members = {}  # Key: Member ID, Value: Member object

    def add_book(self, title: str, author: str, isbn: str):
        if not title.strip():
            raise ValueError("Book title cannot be empty.")
        if not author.strip():
            raise ValueError("Author name cannot be empty.")
        if isbn in self.books:
            raise ValueError("ISBN already exists.")
        
        new_book = Book(title, author, isbn)
        self.books[isbn] = new_book
        print("Book added successfully!")

    def register_member(self, name: str, age: int, member_id: str):
        if not member_id.strip():
            raise ValueError("Member ID cannot be empty.")
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if age <= 0:
            raise ValueError("Age must be greater than 0.")
        if member_id in self.members:
            raise ValueError("Member ID already exists.")
            
        new_member = Member(name, age, member_id)
        self.members[member_id] = new_member
        print("Member registered successfully!")

    def borrow_book(self, member_id: str, isbn: str):
        if member_id not in self.members:
            print("Member not found.")
            return
        if isbn not in self.books:
            print("Book not found.")
            return
            
        member = self.members[member_id]
        book = self.books[isbn]
        
        if not book.available:
            print("Sorry! This book is currently unavailable.")
        else:
            if member.borrow_book(book):
                print("Book borrowed successfully.")

    def return_book(self, member_id: str, isbn: str):
        if member_id not in self.members:
            print("Member not found.")
            return
        if isbn not in self.books:
            print("Book not found.")
            return
            
        member = self.members[member_id]
        book = self.books[isbn]
        
        if book in member.borrowed_books:
            if member.return_book(book):
                print("Book returned successfully.")
        else:
            print("This member didn't borrow this book.")

    def show_books(self):
        if not self.books:
            print("No books available in the library.")
            return
        print("BOOK LIST")
        for book in self.books.values():
            book.display_book()
            print("-" * 20)

    def show_members(self):
        if not self.members:
            print("No members registered yet.")
            return
        print("MEMBER LIST")
        for member in self.members.values():
            member.display_info()
            print("-" * 20)

    def search_book(self, title: str):
        found = False
        for book in self.books.values():
            if book.title.lower() == title.lower():
                if not found:
                    print("Book Found!")
                    found = True
                book.display_book()
                print("-" * 20)
        if not found:
            print("Book not found.")


# ==========================================
# Main Execution Block with User Interface
# ==========================================
def main():
    library = Library()
    
    # Adding some sample data for quick test if needed (Optional)
    # library.add_book("Python Programming", "John Smith", "B101")
    # library.add_book("Data Structures", "Ahmed Ali", "B102")
    # library.register_member("Naimur", 23, "M001")
    
    while True:
        try:
            print("\n=========================================")
            print("        LIBRARY MANAGEMENT SYSTEM        ")
            print("=========================================")
            print("1. Add Book")
            print("2. Register Member")
            print("3. Borrow Book")
            print("4. Return Book")
            print("5. Show All Books")
            print("6. Show All Members")
            print("7. Search Book")
            print("8. Exit")
            
            choice = input("Enter your choice: ").strip()
            
            if choice == '1':
                print("\n----- Add New Book -----")
                title = input("Enter Book Title: ")
                author = input("Enter Author: ")
                isbn = input("Enter ISBN: ")
                library.add_book(title, author, isbn)
                
            elif choice == '2':
                print("\n----- Register Member -----")
                member_id = input("Enter Member ID: ")
                name = input("Enter Name: ")
                try:
                    age = int(input("Enter Age: "))
                except ValueError:
                    print("Error: Age must be a valid integer.")
                    input("Press Enter to continue...")
                    continue
                library.register_member(name, age, member_id)
                
            elif choice == '3':
                print("\n------ Borrow Book ------")
                member_id = input("Enter Member ID: ")
                isbn = input("Enter Book ISBN: ")
                library.borrow_book(member_id, isbn)
                
            elif choice == '4':
                print("\n------ Return Book ------")
                member_id = input("Enter Member ID: ")
                isbn = input("Enter Book ISBN: ")
                library.return_book(member_id, isbn)
                
            elif choice == '5':
                print("\n-------------------------")
                library.show_books()
                
            elif choice == '6':
                print("\n-------------------------")
                library.show_members()
                
            elif choice == '7':
                print("\n------ Search Book ------")
                title = input("Enter Book Title: ")
                library.search_book(title)
                
            elif choice == '8':
                print("\nThank you for using Library Management System.")
                print("Goodbye!")
                break
            else:
                print("Error: Invalid menu choice. Please select between 1 and 8.")
                
        except ValueError as ve:
            print(f"Error: {ve}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            
        input("Press Enter to continue...")

if __name__ == "_main_":
    main()
