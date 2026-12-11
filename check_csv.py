import csv
import sys

BUILD = "315f"

def main() -> None:
    reader = csv.DictReader(sys.stdin)
    rows = list(reader)
    print(f"{BUILD}: rows={len(rows)} cols={len(reader.fieldnames or [])}")

if __name__ == "__main__":
    main()
