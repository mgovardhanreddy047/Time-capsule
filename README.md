# Time Capsule - Letters to Your Future Self

A menu-driven Python program that stores messages as digital time capsules. Each capsule stays locked until the date chosen by its author.

## Features
1. Create a capsule (title, message, unlock date in DD-MM-YYYY)
2. View all capsules with unlock date and status (Locked / Ready)
3. Open a capsule (message if Ready, days remaining if Locked)
4. Show the next capsule to unlock
5. Exit (saves automatically)

Capsules are saved in `capsules.json` and loaded on startup. The unlock date is stored in the file and compared with today's date every time a capsule is opened, so restarting never reveals a message early.

## Validation
- Empty title rejected
- Duplicate title rejected
- Past date rejected (today is allowed, for testing)
- Wrong date format handled
- Missing or damaged file handled

## Concepts used
Class (`Capsule`), list, dictionary, loops, `datetime`, file handling (JSON), exception handling.

## How to run
```
python time_capsule.py
```
Requires Python 3.6+. No extra libraries.

## Limitation
The lock works only inside the program. Anyone who opens `capsules.json` can read the messages, so do not store private information.
