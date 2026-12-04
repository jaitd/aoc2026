from argparse import ArgumentParser


def load_grid(input_file: str) -> list[list[int]]:
    grid = []
    with open(input_file) as file:
        for line in file:
            cleaned = list(line.strip().replace(".", "0").replace("#", "1"))
            grid.append(list(map(int, cleaned)))

    return grid


def greedy_count_squares(grid: list[list[int]]):
    count = 0
    for row in range(len(grid) - 1):  # rows
        for col in range(len(grid[0])):  # cols
            # inner loop - this is bonkers and needs speeding up
            if grid[row][col] != 0 and col + 1 < len(grid[0]):
                for inner_col in range(col + 1, len(grid)):
                    if (
                        grid[row][inner_col] != 0
                        and row + (inner_col - col) < len(grid)
                        and grid[row + (inner_col - col)][col] != 0
                        and grid[row + (inner_col - col)][inner_col] != 0
                    ):
                        count += 1

    return count


if __name__ == "__main__":
    parser = ArgumentParser(prog="solution")
    parser.add_argument("file")
    args = parser.parse_args()

    grid = load_grid(input_file=args.file)
    print(greedy_count_squares(grid))
