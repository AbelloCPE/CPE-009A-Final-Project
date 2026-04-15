from storage import load_subjects
from subjects import get_user_subjects, list_subjects


def review_fill(q):
    print(f"\nQ: {q['question']}")
    answer = input("Your answer: ").strip()
    if answer.lower() == q["answer"].lower():
        print("✓ Correct!")
        return True
    else:
        print(f"✗ Wrong. Answer: {q['answer']}")
        return False


def review_mcq(q):
    print(f"\nQ: {q['question']}")
    labels = ["A", "B", "C", "D"]
    for i in range(len(q["choices"])):
        print(f"  {labels[i]}. {q['choices'][i]}")

    answer = input("Your answer (A/B/C/D): ").strip().upper()
    if answer == q["answer"]:
        print("✓ Correct!")
        return True
    else:
        correct_label = q["answer"]
        correct_idx = labels.index(correct_label)
        print(f"✗ Wrong. Answer: {correct_label}. {q['choices'][correct_idx]}")
        return False


def start_review(username):
    subjects = load_subjects()
    user_subjects = get_user_subjects(username, subjects)

    print("\nPick a subject to review:")
    names = list_subjects(username)
    if len(names) == 0:
        return

    choice = input("Subject name: ").strip()
    if choice not in user_subjects:
        print("Subject not found.")
        return

    questions = user_subjects[choice]
    if len(questions) == 0:
        print("No questions in this subject yet.")
        return

    print(f"\n--- REVIEWING: {choice} ({len(questions)} question(s)) ---")

    score = 0
    total = len(questions)

    for i in range(total):
        print(f"\nQuestion {i + 1} of {total}")
        q = questions[i]
        if q["type"] == "fill":
            if review_fill(q):
                score += 1
        elif q["type"] == "mcq":
            if review_mcq(q):
                score += 1

    print(f"\n--- DONE! Score: {score}/{total} ---")
    if score == total:
        print("Perfect score! 🎉")
    elif score >= total // 2:
        print("Good job! Keep it up.")
    else:
        print("Keep studying, you'll get it!")