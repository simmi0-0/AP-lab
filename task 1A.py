class Library:
    def __init__(self):
        pass

class Member(Library):
    
    def __init__(self, name: str, member_id: str):
        super().__init__()
        
        if not name:
            raise ValueError("Name cannot be empty.")
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = []
    
    def borrow_book(self, book_name: str) -> None:
        if book_name and book_name not in self.__borrowed_books:
            self.__borrowed_books.append(book_name)
            print(f"'{book_name}' borrowed by {self.__name}.")
        elif book_name in self.__borrowed_books:
            print(f"Error: '{book_name}' is already borrowed by {self.__name}.")
        else:
            print("Error: Cannot borrow a book with an empty name.")
    
    def return_book(self, book_name: str) -> None:
        try:
            self.__borrowed_books.remove(book_name)
            print(f"'{book_name}' returned by {self.__name}.")
        except ValueError:
            print(f"Error: '{book_name}' not found in borrowed books of {self.__name}.")
    
    def show_info(self) -> None:
        print(f"\n--- Member Information ---")
        print(f"Member Name: {self.__name}")
        print(f"Member ID: {self.__member_id}") 
        if self.__borrowed_books:
            print(f"Borrowed Books ({len(self.__borrowed_books)}):")
            for book in self.__borrowed_books:
                print(f"  - {book}")
        else:
            print("Currently borrowing 0 books.")
            
            
    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, new_name: str) -> None:
        if not new_name or not new_name.strip():
            raise ValueError("Name cannot be set to an empty string.")
        print(f"Name changed from {self.__name} to {new_name}.")
        self.__name = new_name
        
    @property
    def borrowed_books(self) -> tuple:
        return tuple(self.__borrowed_books)

member1 = Member("Chris Evans", "M101")
member1.borrow_book("The Lord of the Rings")
member1.borrow_book("The Hobbit")
member1.show_info()

member1.name = "Chris E." 
member1.show_info()

print(f"\nBorrowed books (read-only): {member1.borrowed_books}")
try:
    member1.borrowed_books.append("Forbidden Book")
except AttributeError as e:
    print(f"Attempt to modify the list directly failed: {e}")

member1.return_book("The Hobbit")
member1.show_info()