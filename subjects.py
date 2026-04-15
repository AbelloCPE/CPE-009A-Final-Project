from storage import load_subjects, save_subjects


def get_user_subjects(username, subjects):
    if username not in subjects:
        subjects[username] = {}
    return subjects[username]


def list_subjects(username):
    subjects = load_subjects()
    user_subjects = get_user_subjects(username, subjects)

    if len(user_subjects) == 0:
        print("  (No subjects yet)")
        return []

    names = list(user_subjects.keys())
    for i in range(len(names)):
        count = len(user_subjects[names[i]])
        print(f"  {i + 1}. {names[i]}  [{count} question(s)]")
    return names


def add_subject(username):
    subjects = load_subjects()
    user_subjects = get_user_subjects(username, subjects)

    name = input("Subject name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return

    if name in user_subjects:
        print("Subject already exists.")
        return

    user_subjects[name] = []
    subjects[username] = user_subjects
    save_subjects(subjects)
    print(f"Subject '{name}' created!")


def delete_subject(username):
    subjects = load_subjects()
    user_subjects = get_user_subjects(username, subjects)

    print("\nYour subjects:")
    names = list_subjects(username)
    if len(names) == 0:
        return

    choice = input("Enter subject name to delete: ").strip()
    if choice not in user_subjects:
        print("Subject not found.")
        return

    confirm = input(f"Delete '{choice}' and all its questions? (y/n): ").strip().lower()
    if confirm == "y":
        del user_subjects[choice]
        subjects[username] = user_subjects
        save_subjects(subjects)
        print(f"Subject '{choice}' deleted.")


def pick_subject(username):
    subjects = load_subjects()
    user_subjects = get_user_subjects(username, subjects)

    print("\nYour subjects:")
    names = list_subjects(username)
    if len(names) == 0:
        return None, None

    choice = input("Enter subject name: ").strip()
    if choice not in user_subjects:
        print("Subject not found.")
        return None, None

    return choice, user_subjects[choice]


def subjects_menu(username):
    while True:
        print("\n--- SUBJECTS ---")
        print("1. View all subjects")
        print("2. Add subject")
        print("3. Delete subject")
        print("4. Back")

        choice = input("Choice: ").strip()

        if choice == "1":
            print("\nYour subjects:")
            list_subjects(username)
        elif choice == "2":
            add_subject(username)
        elif choice == "3":
            delete_subject(username)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")