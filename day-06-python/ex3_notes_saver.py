from pathlib import Path

# Always saves notes.txt inside the same folder as this script
NOTES_FILE = Path(__file__).parent / "notes.txt"


def add_note():
    note = input("Write your note: ")
    with open(NOTES_FILE, "a") as file:
        file.write(note + "\n")
    print("Note saved!")


def view_notes():
    try:
        with open(NOTES_FILE, "r") as file:
            content = file.read()
        if content.strip() == "":
            print("No notes yet.")
        else:
            print("\n--- YOUR NOTES ---")
            print(content.strip())
    except FileNotFoundError:
        print("No notes yet.")


while True:
    print("\n--- NOTES APP ---")
    print("1. Add note")
    print("2. View notes")
    print("3. Exit")

    choice = input("Choose (1-3): ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
