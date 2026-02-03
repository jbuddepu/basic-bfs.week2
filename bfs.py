from collections import deque

# State: (monkey_position, monkey_status, box_position, has_banana)
initial_state = ("door", "floor", "window", False)
goal_state = ("middle", "box", "middle", True)

positions = ["door", "window", "middle"]

def get_neighbors(state):
    monkey, status, box, banana = state
    neighbors = []

    # Monkey walks
    if status == "floor":
        for p in positions:
            if p != monkey:
                neighbors.append((p, status, box, banana))

    # Monkey pushes the box
    if status == "floor" and monkey == box:
        for p in positions:
            if p != monkey:
                neighbors.append((p, status, p, banana))

    # Monkey climbs onto the box
    if status == "floor" and monkey == box:
        neighbors.append((monkey, "box", box, banana))

    # Monkey grabs the banana
    if monkey == "middle" and box == "middle" and status == "box":
        neighbors.append((monkey, status, box, True))

    return neighbors

def bfs():
    queue = deque([(initial_state, [initial_state])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state == goal_state:
            return path

        if state in visited:
            continue
        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))

    return None

solution = bfs()

for step in solution:
    print(step)
