"""Cat's Out-of-Office entry writer."""
# The cat approved this message between naps.
import os
import sys

MAX_CHARS = 200
ENTRY = 'Auto-reply: my human is on vacation, so the inbox is under new management. Urgent? I will sit on it, stare at it, then nap. Expect a reply never. — Management (the cat)'


def validate(message):
    if message.strip() == "":
        raise ValueError("entry is blank")
    if len(message) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    return message


def main():
    message = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(message)
    except OSError:
        pass
    sys.stdout.write(message + "\n")


if __name__ == "__main__":
    main()
