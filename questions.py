from storage import load_subjects, save_subjects
from subjects import get_user_subjects, list_subjects


def save_questions(username, subject_name, questions):
    subjects = load_subjects()
    subjects[username][subject_name] = questions
    save_subjects(subjects)


def add_fill_blank(questions):
    question = input("Enter the question (use ___ for the blank): ").strip()
    if question == "":
        print("Question cannot be empty.")
        return

    answer = input("Enter the answer: ").strip()
    if answer == "":
        print("Answer cannot be empty.")
        return

    questions.append({
        "type": "fill",
        "question": question,
        "answer": answer
    })
    print("Fill-in-the-blank question added!")


def add_mcq(questions):
    question = input("Enter the question: ").strip()
    if question == "":
        print("Question cannot be empty.")
        return

    print("Enter 4 choices:")
    choices = []
    labels = ["A", "B", "C", "D"]
    for i in range(4):
        c = input(f"  {labels[i]}: ").strip()
        if c == "":
            print("Choice cannot be empty.")
            return
        choices.append(c)

    correct = input("Correct answer (A/B/C/D): ").strip().upper()
    if correct not in labels:
        print("Invalid choice. Must be A, B, C, or D.")
        return

    questions.append({
        "type": "mcq",
        "question": question,
        "choices": choices,
        "answer": correct
    })
    print("MCQ question added!")


def view_questions(questions, subject_name):
    print(f"\nQuestions in '{subject_name}':")
    if len(questions) == 0:
        print("  (No questions yet)")
        return

    for i in range(len(questions)):
        q = questions[i]
        tag = "[Fill]" if q["type"] == "fill" else "[MCQ]"
        print(f"  {i + 1}. {tag} {q['question']}")


def delete_question(questions, subject_name, username):
    view_questions(questions, subject_name)
    if len(questions) == 0:
        return questions

    try:
        num = int(input("Enter question number to delete: ").strip())
        if num < 1 or num > len(questions):
            print("Invalid number.")
            return questions
        removed = questions.pop(num - 1)
        save_questions(username, subject_name, questions)
        print(f"Question deleted: {removed['question']}")
    except ValueError:
        print("Please enter a valid number.")

    return questions


def questions_menu(username, subject_name, questions):
    while True:
        print(f"\n--- QUESTIONS: {subject_name} ---")
        print("1. View questions")
        print("2. Add fill-in-the-blank")
        print("3. Add MCQ")
        print("4. Delete a question")
        print("5. Back")

        choice = input("Choice: ").strip()

        if choice == "1":
            view_questions(questions, subject_name)

        elif choice == "2":
            add_fill_blank(questions)
            save_questions(username, subject_name, questions)

        elif choice == "3":
            add_mcq(questions)
            save_questions(username, subject_name, questions)

        elif choice == "4":
            questions = delete_question(questions, subject_name, username)

        elif choice == "5":
            break

        else:
            print("Invalid choice.")