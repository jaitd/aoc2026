import math
from argparse import ArgumentParser
from collections import Counter


# part 1
def solution_part1(input_file: str):
    counter = Counter()
    with open(input_file) as file:
        while line := file.readline():
            id = int(line.strip())
            counter[id] += 1
    return math.prod([container_id for container_id, _ in counter.most_common(3)])


def solution_part2(input_file: str):
    counter = Counter()
    with open(input_file) as file:
        while line := file.readline():
            id = int(line.strip())
            counter[id] += 1
    return math.prod(
        [container_id for container_id, _ in counter.most_common()[:-4:-1]]
    )


if __name__ == "__main__":
    parser = ArgumentParser(
        prog="solution",
    )
    parser.add_argument("file")
    args = parser.parse_args()

    print(solution_part1(input_file=args.file))
    print(solution_part2(input_file=args.file))
