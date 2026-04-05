TASKS: list[dict] = []


def next_id() -> int:
    return len(TASKS) + 1
