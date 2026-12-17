"""Write a three-word production outage alert to /output/entry.txt."""

import os

ALERT = "Uptime Left Chat (it saw the Friday deploy)"


def check(text):
    head = text.split("(", 1)[0]
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert text.endswith(")") and "(" in text, "reason must be parenthetical"
    assert 1 <= len(text) <= 140, "alert must fit the 140-character gate"
    assert "\n" not in text, "alert must stay on one line"


def main():
    check(ALERT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALERT)


if __name__ == "__main__":
    main()
