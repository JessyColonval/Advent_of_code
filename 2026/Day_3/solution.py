import sys
import time


if __name__ == "__main__":
    INPUT = sys.argv[1]
    t = time.time()

    with open(INPUT, 'r', encoding="utf-8") as f:
        grid = [line.rstrip('\n') for line in f.readlines()]
  
    WIDTH = len(grid[0])
    HEIGHT = len(grid)
    MIN_N = min(HEIGHT, WIDTH)

    FIRST, SECOND = 0, 0
    for h, line in enumerate(grid):
        for w, cell in enumerate(line):
            if cell == '.':
                continue

            # Check if there is a square in the grid for every side length.
            MAX_SIZE = min(MIN_N-w, MIN_N-h)
            for size in range(1, MAX_SIZE):
                b0, b1 = w, h+size
                c0, c1 = w+size, h
                d0, d1 = w+size, h+size
                is_rect = (
                    0 <= b0 < WIDTH and 0 <= b1 < HEIGHT
                    and 0 <= c0 < WIDTH and 0 <= c1 < HEIGHT
                    and 0 <= d0 < WIDTH and 0 <= d1 < HEIGHT
                    and grid[b1][b0] == '#'
                    and grid[c1][c0] == '#'
                    and grid[d1][d0] == '#'
                )
                if is_rect:
                    FIRST += 1

            # Same thing, except that here the side is a vector (x, y).
            for s_w in range(1, WIDTH-w):
                for s_h in range(1, HEIGHT-h):
                    b0, b1 = w+s_w, h+s_h
                    c0, c1 = b0-s_h, b1+s_w
                    d0, d1 = w-s_h, h+s_w
                    is_rect = (
                        0 <= b0 < WIDTH and 0 <= b1 < HEIGHT
                        and 0 <= c0 < WIDTH and 0 <= c1 < HEIGHT
                        and 0 <= d0 < WIDTH and 0 <= d1 < HEIGHT
                        and grid[b1][b0] == '#'
                        and grid[c1][c0] == '#'
                        and grid[d1][d0] == '#'
                    )
                    if is_rect:
                        SECOND += 1
    SECOND += FIRST

    t = time.time() - t

    print(f"The first part solution is {FIRST:d}.")
    print(f"The second part solution is {SECOND:d}.")
    print(f"Found in {t:0.5f}s!")
