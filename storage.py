import json
import os

USERS_FILE = "data_users.json"
SUBJECTS_FILE = "data_subjects.json"


def load(filename):
    if not os.path.exists(filename):
        return {}
    file = open(filename, "r")
    content = file.read()
    file.close()
    if content.strip() == "":
        return {}
    return json.loads(content)


def save(filename, data):
    file = open(filename, "w")
    file.write(json.dumps(data, indent=2))
    file.close()


def load_users():
    return load(USERS_FILE)


def save_users(users):
    save(USERS_FILE, users)


def load_subjects():
    return load(SUBJECTS_FILE)


def save_subjects(subjects):
    save(SUBJECTS_FILE, subjects)