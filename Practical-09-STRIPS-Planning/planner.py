
def plan(start, goal):
    locations = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "D": ["E"],
        "E": ["F"],
        "F": ["G"],
        "G": ["H"],
        "H": []
    }

    queue = [[start]]
    visited = []

    while queue:
        path = queue.pop(0)
        current = path[-1]

        if current == goal:
            return path

        if current not in visited:
            visited.append(current)

            for next_point in locations.get(current, []):
                queue.append(path + [next_point])

    return None
