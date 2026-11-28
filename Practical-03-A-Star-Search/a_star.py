import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state, choice):
    if choice == "misplaced":
        return sum(state[i] != goal[i] and state[i] != 0 for i in range(9))

    distance = 0
    for i in range(9):
        if state[i] != 0:
            x, y = divmod(state[i] - 1, 3)
            r, c = divmod(i, 3)
            distance += abs(x-r) + abs(y-c)
    return distance

def solve(start, choice):
    queue = [(heuristic(start, choice), 0, start, [])]
    visited = set()

    while queue:
        f, g, state, path = heapq.heappop(queue)

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            return path

        zero = state.index(0)
        r, c = divmod(zero, 3)

        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            nr, nc = r+dr, c+dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                pos = nr*3 + nc
                new = list(state)
                new[zero], new[pos] = new[pos], new[zero]
                new = tuple(new)

                if new not in visited:
                    heapq.heappush(queue, (g+1+heuristic(new, choice), g+1, new, path))

    return None
    
