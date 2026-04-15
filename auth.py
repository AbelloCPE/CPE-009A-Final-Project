from storage import load_users, save_users
import datetime


def get_today():
    return str(datetime.date.today())


def get_yesterday():
    yesterday = datetime.date.today() - datetime.timedelta(days=1)
    return str(yesterday)


def register():
    print("\n--- REGISTER ---")
    users = load_users()

    username = input("Enter username: ").strip()
    if username == "":
        print("Username cannot be empty.")
        return None

    if username in users:
        print("Username already exists.")
        return None

    password = input("Enter password: ").strip()
    if password == "":
        print("Password cannot be empty.")
        return None

    users[username] = {
        "password": password,
        "streak": 0,
        "last_login": None
    }
    save_users(users)
    print(f"Account created for '{username}'!")
    return None


def login():
    print("\n--- LOGIN ---")
    users = load_users()

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username not in users:
        print("User not found.")
        return None

    if users[username]["password"] != password:
        print("Wrong password.")
        return None

    today = get_today()
    yesterday = get_yesterday()
    last_login = users[username]["last_login"]

    if last_login == today:
        # Already logged in today, keep streak
        pass
    elif last_login == yesterday:
        # Logged in yesterday, continue streak
        users[username]["streak"] += 1
    else:
        # Missed a day or first login
        users[username]["streak"] = 1

    users[username]["last_login"] = today
    save_users(users)

    streak = users[username]["streak"]
    print(f"\nWelcome back, {username}!")
    print(f"🔥 Current streak: {streak} day(s)")
    return username