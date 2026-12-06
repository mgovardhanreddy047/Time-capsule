"""Mini Project 4: Time Capsule - Letters to Your Future Self

Menu-driven program that stores messages as digital time capsules.
A capsule stays locked until its unlock date (DD-MM-YYYY).
"""

import json
from datetime import datetime, date

DATA_FILE = "capsules.json"
DATE_FORMAT = "%d-%m-%Y"


class Capsule:
    """A single time capsule: title, message and unlock date."""

    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date  # datetime.date

    def is_ready(self, today):
        """Ready on or after the unlock date."""
        return today >= self.unlock_date

    def days_remaining(self, today):
        return (self.unlock_date - today).days

    def status(self, today):
        return "Ready" if self.is_ready(today) else "Locked"

    def to_dict(self):
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT),
        }

    @classmethod
    def from_dict(cls, data):
        unlock = datetime.strptime(data["unlock_date"], DATE_FORMAT).date()
        return cls(data["title"], data["message"], unlock)


# ---------- File handling ----------

def save_capsules(capsules):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([c.to_dict() for c in capsules], f, indent=4)
    except OSError as err:
        print(f"Could not save capsules: {err}")


def load_capsules():
    capsules = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("No saved file found. Starting with no capsules.")
        return capsules
    except (json.JSONDecodeError, OSError):
        print("Saved file could not be read. Starting with no capsules.")
        return capsules

    skipped = 0
    for item in data if isinstance(data, list) else []:
        try:
            capsules.append(Capsule.from_dict(item))
        except (KeyError, ValueError, TypeError):
            skipped += 1
    if skipped:
        print(f"Skipped {skipped} damaged capsule(s) in the file.")
    print(f"Loaded {len(capsules)} capsule(s).")
    return capsules


# ---------- Helpers ----------

def find_capsule(capsules, title):
    """Loop through the list and find a capsule by title (case-insensitive)."""
    for cap in capsules:
        if cap.title.lower() == title.lower():
            return cap
    return None


def read_date(prompt):
    """Return a valid date or None if the format is wrong."""
    text = input(prompt).strip()
    try:
        return datetime.strptime(text, DATE_FORMAT).date()
    except ValueError:
        return None


# ---------- Menu actions ----------

def create_capsule(capsules):
    title = input("Enter title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    if find_capsule(capsules, title):
        print("A capsule with this title already exists.")
        return

    message = input("Enter message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    unlock = read_date("Enter unlock date (DD-MM-YYYY): ")
    if unlock is None:
        print("Invalid date. Please use the format DD-MM-YYYY (e.g. 15-01-2027).")
        return
    if unlock < date.today():
        print("Unlock date cannot be in the past.")
        return

    capsules.append(Capsule(title, message, unlock))
    save_capsules(capsules)
    print("Capsule sealed.")


def view_capsules(capsules):
    if not capsules:
        print("No capsules yet.")
        return
    today = date.today()
    print(f"\n{'No.':<4}{'Title':<30}{'Unlock Date':<14}Status")
    print("-" * 58)
    for i, cap in enumerate(capsules, start=1):
        print(f"{i:<4}{cap.title[:28]:<30}"
              f"{cap.unlock_date.strftime(DATE_FORMAT):<14}{cap.status(today)}")


def open_capsule(capsules):
    title = input("Enter title: ").strip()
    cap = find_capsule(capsules, title)
    if cap is None:
        print("No capsule found with that title.")
        return
    today = date.today()  # checked fresh on every open
    if cap.is_ready(today):
        print(f"\n--- {cap.title} ---")
        print(cap.message)
    else:
        days = cap.days_remaining(today)
        unit = "day" if days == 1 else "days"
        print(f"This capsule is locked. Come back in {days} {unit}.")


def next_to_unlock(capsules):
    today = date.today()
    nxt = None
    for cap in capsules:
        if not cap.is_ready(today):
            if nxt is None or cap.unlock_date < nxt.unlock_date:
                nxt = cap
    if nxt is None:
        print("No locked capsules.")
        return
    days = nxt.days_remaining(today)
    unit = "day" if days == 1 else "days"
    print(f"Next to unlock: '{nxt.title}' on "
          f"{nxt.unlock_date.strftime(DATE_FORMAT)} ({days} {unit} remaining).")


# ---------- Main ----------

def main():
    capsules = load_capsules()
    while True:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_capsule(capsules)
        elif choice == "2":
            view_capsules(capsules)
        elif choice == "3":
            open_capsule(capsules)
        elif choice == "4":
            next_to_unlock(capsules)
        elif choice == "5":
            save_capsules(capsules)
            print("Capsules saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
