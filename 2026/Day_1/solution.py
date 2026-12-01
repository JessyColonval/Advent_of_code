import sys
import time


if __name__ == "__main__":
    INPUT = sys.argv[1]
    start = time.time()

    # Reads the input.
    ids = []
    with open(INPUT, 'r', encoding="utf-8") as f:
        ids = [
            int(line.rstrip('\n'))
            for line in f.readlines()
            if len(line) > 1
        ]

    # Count the number of times each ID appears and sort the dictionary in
    # descending order by the number of occurrences.
    d = {item:ids.count(item) for item in ids}
    sorted_dict = dict(
        sorted(d.items(), key=lambda item: item[1], reverse=True)
    )

    # Gets the sorted IDs.
    KEYS = list(sorted_dict.keys())

    FIRST, SECOND = 0, 0
    if len(KEYS) >= 3:
        FIRST = KEYS[0] * KEYS[1] * KEYS[2]
        SECOND = KEYS[-1] * KEYS[-2] * KEYS[-3]
    t = time.time() - start

    print(f"The first part solution is {FIRST:d}.")
    print(f"The second part solution is {SECOND:d}.")
    print(f"Found in {t:0.5f}s!")
