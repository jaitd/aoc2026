from argparse import ArgumentParser
from collections import Counter


def load_robot_paths(input_file: str) -> list[str]:
    with open(input_file) as file:
        return [line.strip() for line in file]


LOCATION_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
FURTHEST_NEXT_MAP = {
    "r": ["r", "v", "b", "g", "y", "o"],
    "o": ["o", "r", "v", "b", "g", "y"],
    "y": ["y", "o", "r", "v", "b", "g"],
    "g": ["g", "y", "o", "r", "v", "b"],
    "b": ["b", "g", "y", "o", "r", "v"],
    "v": ["v", "b", "g", "y", "o", "r"],
}


# part 1
def get_path_length(robot_path: str) -> int:
    current_position = 0
    path_length = 0
    for step in robot_path:
        if current_position < LOCATION_MAP[step]:
            path_length += LOCATION_MAP[step] - current_position
        else:
            path_length += 6 - (current_position - LOCATION_MAP[step])
        current_position = LOCATION_MAP[step]
    return path_length


# part 2
def reprogram_longest_path(robot_path: str) -> str:
    counts = Counter(robot_path)
    new_robot_path = []
    current_location = "r"
    for _ in range(len(robot_path)):
        for furthest_next_stop in FURTHEST_NEXT_MAP[current_location]:
            if counts[furthest_next_stop]:
                new_robot_path.append(furthest_next_stop)
                current_location = furthest_next_stop
                counts[furthest_next_stop] -= 1
                break

    return "".join(new_robot_path)


if __name__ == "__main__":
    parser = ArgumentParser(
        prog="solution",
    )
    parser.add_argument("file")
    args = parser.parse_args()

    robot_paths = load_robot_paths(input_file=args.file)
    for robot_path in robot_paths:
        # print("length: ", get_path_length(robot_path=robot_path))
        print(
            "reprogrammed path length",
            get_path_length(reprogram_longest_path(robot_path=robot_path)),
        )
