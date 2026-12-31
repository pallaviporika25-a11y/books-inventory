from inventory.services import (
    get_all_books,
    add_book,
    search_book,
    delete_book,
    update_quantity
)

from inventory.storage import load_books, save_books


def main():
    load_books()

    while True:
        print("\n===== BOOK INVENTORY =====")
        print("1. View Books")
        print("2. Add Book")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Update Quantity")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                for book in get_all_books():
                    print(book)

            elif choice == "2":
                book = {
                    "id": int(input("Book ID: ")),
                    "title": input("Book Title: "),
                    "author": input("Author: "),
                    "price": float(input("Price: ")),
                    "quantity": int(input("Quantity: "))
                }
                print(add_book(book))
                save_books()

            elif choice == "3":
                book_id = int(input("Enter Book ID: "))
                print(search_book(book_id))

            elif choice == "4":
                book_id = int(input("Enter Book ID: "))
                print(delete_book(book_id))
                save_books()

            elif choice == "5":
                book_id = int(input("Enter Book ID: "))
                quantity = int(input("Enter new quantity: "))
                print(update_quantity(book_id, quantity))
                save_books()

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice")

        except (ValueError, Exception) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()