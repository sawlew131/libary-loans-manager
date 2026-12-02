# cli.py - Command Line Interface for Library Loans Manager
import shlex
from core import Library, Book

lib = Library()
lib.load_from_file()

def show_help():
    print("\nCommands:")
    print("  add <id> \"<title>\" \"<author>\" <copies>  e.g. add 1 \"Dune Part Two\" \"Frank Herbert\" 2")
    print("  list")
    print("  find <id>")
    print("  borrow <id> <name>")
    print("  return <id>")
    print("  delete <id>")
    print("  help")
    print("  quit")

print("Library Loans Manager - type 'help'")
show_help()

while True:
    raw = input("\n> ").strip()
    if not raw:
        continue

    try:
        parts = shlex.split(raw)
    except ValueError:
        print("Error: check your quotes - use \" \" around multi-word titles")
        continue

    if not parts:
        continue

    cmd = parts[0].lower()

    if cmd == "quit":
        lib.save_to_file()
        print("Saved. Bye!")
        break

    elif cmd == "help":
        show_help()

    elif cmd == "add":
        # add 1 "Dune Part Two" "Frank Herbert" 2
        try:
            if len(parts) != 5:
                raise ValueError
            book_id = int(parts[1])
            copies = int(parts[4])
            if copies < 1:
                raise ValueError
            book = Book(book_id, parts[2], parts[3], copies)
            lib.insert(book)
            lib.save_to_file()
            print(f"Added {parts[2]}")
        except ValueError:
            print('Use: add <id> "<title>" "<author>" <copies>')

    elif cmd == "list":
        books = lib.show_all()
        if not books:
            print("No books yet")
        for b in books:
            print(f"{b.id} - {b.title} by {b.author} ({b.copies} left)")

    elif cmd == "find":
        try:
            book = lib.find(int(parts[1]))
            if book:
                print(f"{book.id} - {book.title} by {book.author} ({book.copies} left)")
            else:
                print("Not found")
        except (IndexError, ValueError):
            print("Use: find <id>")

    elif cmd == "borrow":
        try:
            ok = lib.borrow_book(int(parts[1]), parts[2])
            if ok:
                lib.save_to_file()
            print("Borrowed!" if ok else "Can't borrow - not found or no copies")
        except (IndexError, ValueError):
            print("Use: borrow <id> <name>")

    elif cmd == "return":
        try:
            ok = lib.return_book(int(parts[1]))
            if ok:
                lib.save_to_file()
            print("Returned!" if ok else "Can't return - not on loan")
        except (IndexError, ValueError):
            print("Use: return <id>")

    elif cmd == "delete":
        try:
            ok = lib.delete_book(int(parts[1]))
            if ok:
                lib.save_to_file()
            print("Deleted!" if ok else "Can't delete - not found")
        except (IndexError, ValueError):
            print("Use: delete <id>")

    else:
        print("Unknown command - type 'help'")
        