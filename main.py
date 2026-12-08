from models.book import Book
from models.member import Member
from models.shelf import Shelf
from services.library import Library
import os
import time

# GUI Rendering helpers


def clear_screen() -> None:
    """
    Clear the terminal screen on Windows, Linux, and macOS
    (Specifically made this so it works for you, Prof. Jo, on Linux)
    """
    os.system("cls" if os.name == "nt" else "clear")


def row_print(txt: str):
    print(
        f"\n=============================\n{txt}\n=============================\n"
    )


def pause(seconds: float = 0) -> None:
    if seconds > 0:
        time.sleep(seconds)
    else:
        input("\nPress Enter to continue...").strip()


def printe(e):
    print(f"\nError: {e}")


def dict_print(dict_list: list[dict]):
    for dict in dict_list:
        print("\n")
        for key in dict.keys():
            print(f"\n{key}: {dict.get(key)}")


def int_check(value: str) -> int:
    try:
        return int(value)
    except (TypeError, ValueError) as e:
        raise ValueError("Invalid input. Please enter a valid number.") from e


def string_check(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Input cannot be empty.")
    return value


def get_int_in(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        try:
            return int_check(value)
        except ValueError as e:
            printe(e)


def get_string_in(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        try:
            return string_check(value)
        except ValueError as e:
            printe(e)


# main menu


def main():

    lib = Library("Codex of Copium")

    row_print("Loading Demo Library Records")
    pause(3)
    lib.load_all()

    while True:

        clear_screen()
        row_print(lib.name)
        print("\n1- Register or Search Members")
        print("\n2- View or Add/Remove Books")
        print("\n3- View or Add/Remove Shelves")
        print("\n4- Checkout or Return Books")
        print("\n5- View Lease Histories")
        print("\n6- Save and Exit")

        choice = get_int_in("\n\nSelect an Option (1-6): ")

        match choice:
            case 1:
                clear_screen()
                row_print("MEMBER CONTROL")
                print("\n1- Register a new Member")
                print("\n2- Search Members")
                option = get_int_in("\n\nSelect an Option (1-2): ")
                if option == 1:
                    mem_id = get_int_in("\n- Enter Member ID: ")
                    mem_name = get_string_in("\n- Enter Member Name: ")
                    mem_email = get_string_in("\n- Enter Member Email: ")
                    clear_screen()
                    print("\nCreating New Member...")
                    pause(2)
                    try:
                        new_mem = Member(mem_id, mem_name, mem_email)
                        lib.register_member(new_mem)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nMember Created Succesfully!")
                elif option == 2:
                    mem_id = get_int_in("\n- Enter Member ID: ")
                    print("\nSearching For Member...")
                    pause(2)
                    try:
                        target = lib.find_member(mem_id)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\nMember Found!\n")
                        print(target)
                        print(target.get_summary())
                else:
                    print("Invalid option. Please choose 1-2.")
                pause()
            case 2:
                clear_screen()
                row_print("BOOK CONTROL")
                print("\n1- Add New Book")
                print("\n2- Remove Existing Book")
                print("\n3- View Book(s)")
                option = get_int_in("\n\nSelect an Option (1-3): ")
                if option == 1:
                    book_id = get_int_in("\n- Enter Book ID: ")
                    book_title = get_string_in("\n- Enter Book Title: ")
                    book_auth = get_string_in("\n- Enter Author Name: ")
                    book_genre = get_string_in("\n- Enter Book Genre: ")
                    shelf_id = get_int_in(
                        "\n- Enter Shelf ID to add book on: "
                    )
                    clear_screen()
                    print("\nCreating and Adding New Book...")
                    pause(2)
                    try:
                        new_book = Book(
                            book_id, book_title, book_auth, book_genre
                        )
                        lib.add_book_to_shelf(shelf_id, new_book)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nBook Created and Added Succesfully!")
                elif option == 3:
                    print("\n1- Search By ID")
                    print("\n2- Search by Title, Author, or Genre")
                    print("\n3- Show All Books")
                    sub_option = get_int_in("\n\nSelect an Option (1-3): ")
                    if sub_option == 1:
                        book_id = get_int_in("\n- Enter Book ID: ")
                        clear_screen()
                        print("\nSearching for Book by ID...")
                        pause(2)
                        try:
                            target = lib.find_book(book_id)
                        except ValueError as e:
                            printe(e)
                        else:
                            print("\nBook Found!\n")
                            print(target)
                    elif sub_option == 2:
                        query = get_string_in(
                            "\n- Enter Book Title, Author Name, or Genre (Only Enter one): "
                        )
                        clear_screen()
                        print("\nSearching for Book(s)...")
                        pause(2)
                        target = lib.search_books(query)
                        if target:
                            print("\nBook Found!\n")
                            for book in target:
                                print(book)
                        else:
                            print("\nBook Not Found")
                    elif sub_option == 3:
                        clear_screen()
                        print("\nRetreiving all Books...")
                        pause(2)
                        all_books = lib.find_book()
                        if all_books:
                            for book in all_books:
                                print(f"\n{book}")
                        else:
                            print("The Library is empty :(")
                    else:
                        print("Invalid option. Please choose 1-3.")
                        pause(1.2)
                elif option == 2:
                    book_id = get_int_in("\n- Enter Book ID: ")
                    clear_screen()
                    print("\nRemoving Book...")
                    pause(2)
                    try:
                        lib.remove_book_from_shelf(book_id)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nBook Removed Succesfully!")
                else:
                    print("Invalid option. Please choose 1-3.")
                pause()

            case 3:
                clear_screen()
                row_print("SHELF CONTROL")
                print("\n1- Add New Shelf")
                print("\n2- Remove Existing Shelf")
                print("\n3- View Shelf(s)")
                option = get_int_in("\n\nSelect an Option (1-3): ")
                if option == 1:
                    shelf_id = get_int_in("\n- Enter Shelf ID: ")
                    shelf_genre = get_string_in("\n- Enter Shelf Genre: ")
                    shelf_cap = get_int_in("\n- Enter Shelf Capacity: ")
                    clear_screen()
                    print("\nCreating and Adding New Shelf...")
                    pause(2)
                    try:
                        new_shelf = Shelf(shelf_id, shelf_genre, shelf_cap)
                        lib.add_shelf(new_shelf)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nShelf Created and Added Succesfully!")
                elif option == 2:
                    shelf_id = get_int_in("\n- Enter Shelf ID: ")
                    clear_screen()
                    print("\nRemoving Shelf...")
                    pause(2)
                    try:
                        lib.remove_shelf(shelf_id)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nShelf Removed Succesfully!")
                elif option == 3:
                    print("\n1- Search Shelf By ID")
                    print("\n2- Show All Shelves")
                    sub_option = get_int_in("\n\nSelect an Option (1-2): ")
                    if sub_option == 1:
                        shelf_id = get_int_in("\n- Enter Shelf ID: ")
                        clear_screen()
                        print("\nSearching for Shelf by ID...")
                        pause(2)
                        try:
                            target = lib.find_shelf(shelf_id)
                        except ValueError as e:
                            printe(e)
                        else:
                            print("\nShelf Found!\n")
                            print(target)
                            print(target.get_stats())
                    elif sub_option == 2:
                        clear_screen()
                        print("\nRetreiving all Shelves...")
                        pause(2)
                        if lib.shelves:
                            for shelf in lib.shelves:
                                print(f"\n{shelf}")
                        else:
                            print("\nThe Library has no shelves :(")
                    else:
                        print("Invalid option. Please choose 1-2.")
                        pause(1.2)
                else:
                    print("Invalid option. Please choose 1-3.")
                pause()

            case 4:
                clear_screen()
                row_print("CHECKOUT & RETURN")
                print("\n1- Checkout a Book")
                print("\n2- Return a Book")
                option = get_int_in("\n\nSelect an Option (1-2): ")
                if option == 1:
                    mem_id = get_int_in("\n- Enter Member ID: ")
                    book_id = get_int_in("\n- Enter Book ID: ")
                    clear_screen()
                    print("\nProcessing Book Checkout...")
                    pause(2)
                    try:
                        lib.checkout_book(mem_id, book_id)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nBook Checked Out Succesfully!")
                elif option == 2:
                    mem_id = get_int_in("\n- Enter Member ID: ")
                    book_id = get_int_in("\n- Enter Book ID: ")
                    clear_screen()
                    print("\nProcessing Book Return...")
                    pause(2)
                    try:
                        lib.return_book(mem_id, book_id)
                    except ValueError as e:
                        printe(e)
                    else:
                        print("\n\nBook Returned Succesfully!")
                else:
                    print("Invalid option. Please choose 1-2.")
                pause()

            case 5:
                clear_screen()
                row_print("LEASE HISTORIES")
                mem_id = get_int_in("\n- Enter Member ID: ")
                clear_screen()
                print("\nChecking Member History...")
                pause(2)
                try:
                    target = lib.find_member(mem_id)
                    books_returned = target.history
                    books_borrowing = target.borrowed_books

                except ValueError as e:
                    print(e)

                else:
                    print("\n- Active Leases:")
                    if books_borrowing:
                        for book in books_borrowing:
                            print(f"\n{book}")
                    else:
                        print(
                            "\nThis Member is not currently borrowing any books"
                        )

                    print("\n- Books Returned:")
                    if books_returned:
                        dict_print(books_returned)
                    else:
                        print("\nThis Member has never returned any books")

                pause()

            case 6:
                clear_screen()
                row_print("SAVING & EXITING")
                print("\nSaving Library Records to CSV...")
                pause(2)
                lib.save_all()
                print("\nAll Records Saved! Goodbye.")
                pause(1.5)
                break

            case _:
                print("Invalid option. Please choose 1-6...")
                pause(1.2)


if __name__ == "__main__":
    main()
