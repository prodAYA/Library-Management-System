from models.book import Book
from models.shelf import Shelf
from models.member import Member
import csv


class Library:
    """Manages library inventory, member loans, and CSV file operations"""

    BOOK_FIELDS = [
        "book_id",
        "title",
        "author",
        "genre",
        "date_borrowed",
        "is_available",
    ]

    SHELF_FIELDS = ["shelf_id", "genre", "capacity", "book_ids"]

    MEMBER_FIELDS = ["member_id", "name", "email", "borrowed_books", "history"]

    def __init__(
        self,
        name,
        shelves: list[Shelf] | None = None,
        members: list[Member] | None = None,
    ):
        """Initialize a Library instance with shelves, members, and data path."""
        self.name = name
        self.shelves = shelves if shelves is not None else []
        self.members = members if members is not None else []

    def add_shelf(self, shelf: Shelf) -> None:
        """Register a new Shelf if its shelf_id does not already exist"""
        for existing_shelves in self.shelves:
            if shelf.shelf_id == existing_shelves.shelf_id:
                raise ValueError(
                    f"Shelf ID: {shelf.shelf_id} already exists in Library"
                )
        self.shelves.append(shelf)
        return

    def find_shelf(self, shelf_id: int) -> Shelf:
        """Return the Shelf matching shelf_id or raise ValueError"""
        for shelf in self.shelves:
            if shelf.shelf_id == shelf_id:
                return shelf
        raise ValueError(f"Shelf with ID {shelf_id} not found.")

    def add_book_to_shelf(self, shelf_id: int, book: Book) -> None:
        """Validate global book_id uniqueness and add book to target shelf."""
        for existing_shelf in self.shelves:
            for existing_book in existing_shelf.books:
                if existing_book.book_id == book.book_id:
                    raise ValueError(
                        f"Book ID {book.book_id} already exists in library."
                    )
        target_shelf = self.find_shelf(shelf_id)
        target_shelf.add_book(book)

    def remove_book_from_shelf(self, book_id: int) -> None:
        """Remove an available book from the specified shelf."""
        target_shelf, book = self.find_book(book_id, True)
        if not book.is_available:
            raise ValueError(
                f"Cannot remove '{book.title}' while it is checked out."
            )
        target_shelf.remove_book(book_id)

    def remove_shelf(self, shelf_id: int) -> None:
        """Remove a shelf if none of its books are currently checked out."""
        target_shelf = self.find_shelf(shelf_id)
        if any(not book.is_available for book in target_shelf.books):
            raise ValueError(
                f"Cannot remove Shelf {shelf_id}: it has checked-out books."
            )
        self.shelves.remove(target_shelf)

    def register_member(self, member: Member) -> None:
        """Register a new Member if their member_id doesnt already exist"""
        for existing_members in self.members:
            if member.member_id == existing_members.member_id:
                raise ValueError(
                    f"A member with Member ID: {member.member_id} already exists in Library"
                )
        self.members.append(member)
        return

    def find_member(self, member_id: int) -> Member:
        """Return the Member matching member_id else raise ValueError."""
        for member in self.members:
            if member.member_id == member_id:
                return member
        raise ValueError(f"Member with ID {member_id} not found.")

    def find_book(self, book_id: int = None, req_shelf: bool = False) -> Book | tuple[Shelf, Book] | list[Book]:
        """Return the Book (and optionally the shelf it is found on) matching book_id, or all books across shelves else raise ValueError."""
        if book_id is not None:
            for shelf in self.shelves:
                for book in shelf.books:
                    if book.book_id == book_id:
                        if req_shelf:
                            return shelf, book
                        else:
                            return book
        else:
            return [book for shelf in self.shelves for book in shelf.books]
        raise ValueError(f"Book with ID {book_id} not found in library.")

    def checkout_book(self, member_id: int, book_id: int) -> None:
        """
        Check out a Book to a registered Member if:
        - That member exists in the library record
        - The book exists in the Library record
        """
        current_member = self.find_member(member_id)
        target_book = self.find_book(book_id)
        current_member.borrow_book(target_book)
        return

    def return_book(self, member_id: int, book_id: int) -> None:
        """Process a book return for a registered (existing) Member"""
        current_member = self.find_member(member_id)
        current_member.return_book(book_id)
        return

    def search_books(self, query: str) -> list[Book]:
        """Search all Shelves in the Library to find books by Title, Author, or Genre"""
        result = []
        for shelf in self.shelves:
            for book in shelf.books:
                if book.matches_query(query):
                    result.append(book)
        return result

    def write_csv(
        self, filepath: str, fieldnames: list[str], rows: list[dict]
    ) -> None:
        """Write a list of serialized dictionaries to a CSV file."""
        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def save_all(self) -> None:
        """Persist and save all books, shelves, and members to relevant CSV files"""
        all_books = [
            book.to_dict() for shelf in self.shelves for book in shelf.books
        ]
        all_shelves = [shelf.to_dict() for shelf in self.shelves]
        all_members = [member.to_dict() for member in self.members]

        self.write_csv("data/books.csv", self.BOOK_FIELDS, all_books)
        self.write_csv("data/shelves.csv", self.SHELF_FIELDS, all_shelves)
        self.write_csv("data/members.csv", self.MEMBER_FIELDS, all_members)

    def load_all(self) -> None:
        """
        Load books, shelves, and members from CSV and re-link objects in the order:
        - read from books.csv and create book objects
        - store all book objects in a dictionary (books_by_id) with book.id as keys pointing to each book
        - read from shelves.csv and create all shelf objects
        - use book_ids (a string representation of all books previously kept in that shelf) to find relevant books in books_by_id and add them to the shelf
        - read from members.csv and create all memeber objects
        - use borrowed_books (a string representation of all books currently in that members possession) to find borrowed books in books_by_id and add them to members.borrowed_books
        """
        try:
            self.shelves.clear()
            self.members.clear()

            books_by_id: dict[int, Book] = {}
            with open(
                "data/books.csv", mode="r", newline="", encoding="utf-8"
            ) as file:
                for row in csv.DictReader(file):
                    book = Book.from_dict(row)
                    books_by_id[book.book_id] = book

            with open(
                "data/shelves.csv", mode="r", newline="", encoding="utf-8"
            ) as file:
                for row in csv.DictReader(file):
                    shelf = Shelf.from_dict(row)
                    raw_ids = row.get("book_ids", "")
                    if raw_ids:
                        for id_str in raw_ids.split(";"):
                            book = books_by_id.get(int(id_str))
                            if book:
                                shelf.add_book(book)
                    self.shelves.append(shelf)

            with open(
                "data/members.csv", mode="r", newline="", encoding="utf-8"
            ) as file:
                for row in csv.DictReader(file):
                    member = Member.from_dict(row)
                    raw_ids = row.get("borrowed_books", "")
                    if raw_ids:
                        for id_str in raw_ids.split(";"):
                            book = books_by_id.get(int(id_str))
                            if book:
                                member.borrowed_books.append(book)
                    self.members.append(member)

        except FileNotFoundError:
            self.shelves.clear()
            self.members.clear()
