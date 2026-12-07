"""Campus budget prototype."""
import sys

def parse_cents(value):
    try:
        return int(float(value))
    except (ValueError, TypeError):
        return 0

def calculate_remaining(income, expenses):
    expenses = list(expenses)
    return max(0, income - (expenses[0] if expenses else 0))

def money(cents):
    return "$" + str(cents / 100)

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    income = parse_cents(args[0]) if args else 0
    expenses = [parse_cents(value) for value in args[1:]]
    print("Remaining: " + money(calculate_remaining(income, expenses)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
