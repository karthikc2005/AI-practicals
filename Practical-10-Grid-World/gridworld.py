
def value_iteration():
    rows = 3
    cols = 3
    goal = (2, 2)
    gamma = 0.9

    values = [[0 for _ in range(cols)] for _ in range(rows)]

    for _ in range(100):
        new_values = [row[:] for row in values]

        for r in range(rows):
            for c in range(cols):
                if (r, c) == goal:
                    new_values[r][c] = 10
                    continue

                rewards = []

                for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                    nr, nc = r+dr, c+dc

                    if 0 <= nr < rows and 0 <= nc < cols:
                        reward = -1
                        if (nr, nc) == goal:
                            reward = 10

                        rewards.append(reward + gamma * values[nr][nc])

                new_values[r][c] = max(rewards)

        values = new_values

    return values
    
