from argparse import ArgumentParser
from collections import Counter


def load_robot_paths(input_file: str) -> list[str]:
    with open(input_file) as file:
        return [line.strip() for line in file]


RING = "roygbv"


def distance(src: str, dst: str) -> int:
    return (RING.index(dst) - RING.index(src)) % len(RING) or len(RING)


# part 1
def get_path_length(robot_path: str) -> int:
    current_position = RING[0]
    path_length = 0
    for step in robot_path:
        path_length += distance(current_position, step)
        current_position = step
    return path_length


# part 2
def reprogram_longest_path(robot_path: str) -> str:
    counts = Counter(robot_path)
    new_robot_path = []
    current_position = RING[0]
    for _ in range(len(robot_path)):
        furthest_next_stop = max(
            counts, key=lambda stop: distance(current_position, stop)
        )

        new_robot_path.append(furthest_next_stop)
        current_position = furthest_next_stop
        counts[furthest_next_stop] -= 1
        if counts[furthest_next_stop] == 0:
            del counts[furthest_next_stop]

    return "".join(new_robot_path)


if __name__ == "__main__":
    parser = ArgumentParser(
        prog="solution",
    )
    parser.add_argument("file")
    args = parser.parse_args()

    robot_paths = load_robot_paths(input_file=args.file)
    for robot_path in robot_paths:
        print("length: ", get_path_length(robot_path=robot_path))
        print(
            "reprogrammed path length",
            get_path_length(reprogram_longest_path(robot_path=robot_path)),
        )
