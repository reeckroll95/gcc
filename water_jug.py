# Water Jug Problem using BFS 

MAX = 100

class State:
    def __init__(self, x, y):
        self.x = x
        self.y = y

queue = []
parent = [[None for _ in range(MAX)] for _ in range(MAX)]
visited = [[0 for _ in range(MAX)] for _ in range(MAX)]

front = 0
rear = 0

def enqueue(s):
    global rear
    queue.append(s)
    rear += 1

def dequeue():
    global front
    s = queue[front]
    front += 1
    return s

def isEmpty():
    return front == rear

def printPath(s):
    if s.x == -1 and s.y == -1:
        return
    p = parent[s.x][s.y]
    printPath(p)
    print(f"Jug1 = {s.x}, Jug2 = {s.y}")

def waterJug(A, B, target):
    start = State(0, 0)
    parent[0][0] = State(-1, -1)
    enqueue(start)
    visited[0][0] = 1

    while not isEmpty():
        cur = dequeue()
        x = cur.x
        y = cur.y

        if x == target or y == target:
            print("\nSolution found!\n")
            print("Intermediate steps:")
            printPath(cur)
            return

        nextStates = [
            State(A, y),  # Fill Jug1
            State(x, B),  # Fill Jug2
            State(0, y),  # Empty Jug1
            State(x, 0),  # Empty Jug2
            State(x - min(x, B - y), y + min(x, B - y)),  # Pour Jug1 → Jug2
            State(x + min(y, A - x), y - min(y, A - x))   # Pour Jug2 → Jug1
        ]

        for s in nextStates:
            if (0 <= s.x <= A and 0 <= s.y <= B and
                not visited[s.x][s.y]):
                visited[s.x][s.y] = 1
                parent[s.x][s.y] = cur
                enqueue(s)

    print("No solution exists.")

# Main function
A = int(input("Enter capacity of Jug 1: "))
B = int(input("Enter capacity of Jug 2: "))
T = int(input("Enter target amount: "))

if T > A and T > B:
    print("Target cannot be achieved.")
else:
    waterJug(A, B, T)