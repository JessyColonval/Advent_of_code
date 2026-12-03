import sys
import time


if __name__ == "__main__":
    INPUT = sys.argv[1]
    t = time.time()

    with open(INPUT, 'r', encoding="utf-8") as f:
        lines = f.readlines()
        program = lines[0].rstrip('\n')

    program = 'r'+program
    PATTERN = "roygbv"
    POS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    FIRST = 0
    start = 0
    for i in range(1, len(program)):
        if program[i] == program[start]:
            d = len(POS)
        else:
            if POS[program[start]] < POS[program[i]]:
                d = POS[program[i]] - POS[program[start]]
            else:
                d = len(POS) - (POS[program[start]] - POS[program[i]])
        FIRST += d
        start = i

    # For the second part, I just count the number of occurrences by color.
    d = {color:program.count(color) for color in POS.keys()}

    # There is no 'y' in my program, so it is ignored in the calculation.
    # Going from 'g' to 'o' equals 4 because of this absence.
    SECOND = (
        6 * (d['r']-1) + 5
        + 6 * (d['v']-1) + 5
        + 6 * (d['b']-1) + 5
        + 6 * (d['g']-1) + 4
        + 6 * (d['o']-1)
    )

    t = time.time() - t

    print(f"The first part solution is {FIRST:d}.")
    print(f"The second part solution is {SECOND:d}.")
    print(f"Found in {t:0.5f}s!")
