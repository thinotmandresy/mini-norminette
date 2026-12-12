import sys

WIDTH = 30

progress = {
    "day": 0,
    "xp": 0,
    "streak": 0,
    "black_hole": 30,
}


def print_usage():
    print("""Usage:
    ./piscine status
    ./piscine day <number>
    ./piscine test <day> <exercise>
    ./piscine exam""")


def print_status(data):
    print("╔" + "═" * WIDTH + "╗")
    print("║" + "PYTHON PISCINE".center(WIDTH) + "║")
    print("╠" + "═" * WIDTH + "╣")
    rows = [
        ("DAY", f"{data['day']:02d} / 30"),
        ("XP", f"{data['xp']}"),
        ("STREAK", f"{data['streak']} DAYS"),
        ("BLACK HOLE", f"{data['black_hole']} DAYS"),
    ]
    label_width = max(len(label) for label, _ in rows) + 1
    for label, value in rows:
        text = " " + label.ljust(label_width) + value
        print("║" + text.ljust(WIDTH) + "║")
    print("╚" + "═" * WIDTH + "╝")


def main():
    if (len(sys.argv) < 2):
        print("PYTHON PISCINE")
        print_usage()
        return

    command = sys.argv[1]
    if command == "status":
        print_status(progress)
    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main()
