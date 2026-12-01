import math
from argparse import ArgumentParser
from collections import Counter


def load_counts(input_file: str) -> Counter[int]:
    with open(input_file) as file:
        return Counter(int(line) for line in file)


# part 1
def solution_part1(counter: Counter[int]):
    return math.prod(container_id for container_id, _ in counter.most_common(3))


# part 2
def solution_part2(counter: Counter[int]):
    return math.prod(container_id for container_id, _ in counter.most_common()[-3:])


if __name__ == "__main__":
    parser = ArgumentParser(
        prog="solution",
    )
    parser.add_argument("file")
    args = parser.parse_args()

    counter = load_counts(input_file=args.file)
    print(solution_part1(counter=counter))
    print(solution_part2(counter=counter))
