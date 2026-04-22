from collections import deque

class Node:
    def __init__(self, d):
        self.data, self.left, self.right = d, None, None

# Build tree
def build(nodes, i=[-1]):
    i[0] += 1
    if nodes[i[0]] == 'N':
        return None
    root = Node(nodes[i[0]])
    root.left = build(nodes, i)
    root.right = build(nodes, i)
    return root

# Display (Level Order)
def display(root):
    print("\n--- Tree Structure (Level Order) ---")
    q = deque([root])
    while q:
        for _ in range(len(q)):
            n = q.popleft()
            print(n.data, end=" ")
            if n.left: q.append(n.left)
            if n.right: q.append(n.right)
        print()

# BFS
def bfs(root, goal):
    q = deque([root])
    while q:
        n = q.popleft()
        print(n.data, end=" -> ")
        if n.data == goal:
            print(f"\nGoal Node '{goal}' found!")
            return
        if n.left: q.append(n.left)
        if n.right: q.append(n.right)
    print("\nGoal Node not found.")

# DFS
def dfs(root, goal):
    if not root: return False
    print(root.data, end=" -> ")
    if root.data == goal:
        print(f"\nGoal Node '{goal}' found!")
        return True
    return dfs(root.left, goal) or dfs(root.right, goal)

# Main
nodes = [
    'a','b','d','h','N','N','i','N','N',
    'e','j','N','N','k','N','N',
    'c','f','l','N','N','m','N','N',
    'g','n','N','N','o','N','N'
]

root = build(nodes)

print("--- Blind Search Implementation ---")
display(root)

goal = input("\nEnter the goal Node from the given tree: ")

print("\n--- Breadth First Search Path ---")
bfs(root, goal)

print("\n--- Depth First Search Path ---")
dfs(root, goal)