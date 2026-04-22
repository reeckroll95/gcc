import heapq

class PuzzleState:
    def __init__(self, board, parent=None, move=None, depth=0, cost=0):
        self.board, self.parent, self.move, self.depth, self.cost = board, parent, move, depth, cost
    def __lt__(self, other): return self.cost < other.cost

def print_board(b):
    print("+---+---+---+")
    for i in range(0, 9, 3):
        print("|" + "".join(f" {str(x) if x else ' '} |" for x in b[i:i+3]))
        print("+---+---+---+")

moves = {'U':-3,'D':3,'L':-1,'R':1}

def heuristic(b, g):
    return sum(abs(i//3 - g.index(x)//3) + abs(i%3 - g.index(x)%3)
               for i,x in enumerate(b) if x)

def move_tile(b, m, pos):
    nb = b[:]; new = pos + moves[m]
    nb[pos], nb[new] = nb[new], nb[pos]
    return nb

def a_star(start, goal):
    open_list = []
    closed = set()
    heapq.heappush(open_list, PuzzleState(start, cost=heuristic(start, goal)))

    while open_list:
        cur = heapq.heappop(open_list)
        if cur.board == goal: return cur
        closed.add(tuple(cur.board))
        pos = cur.board.index(0)

        for m in moves:
            if (m=='U' and pos<3) or (m=='D' and pos>5) or \
               (m=='L' and pos%3==0) or (m=='R' and pos%3==2):
                continue

            nb = move_tile(cur.board, m, pos)
            if tuple(nb) in closed: continue

            heapq.heappush(open_list, PuzzleState(
                nb, cur, m, cur.depth+1,
                cur.depth+1 + heuristic(nb, goal)
            ))
    return None

def print_solution(sol):
    path = []
    while sol: path.append(sol); sol = sol.parent
    path.reverse()

    print("\nSolution Steps:\n")
    for s in path:
        if s.move: print(f"Move: {s.move}")
        print_board(s.board)
    print(f"\nTotal Moves Required: {len(path)-1}")

# -------- INPUT --------
print("Enter INITIAL puzzle state (0 for blank)")
initial = list(map(int, input("Enter 9 numbers: ").split()))

print("\nEnter GOAL puzzle state")
goal = list(map(int, input("Enter 9 numbers: ").split()))

if len(initial)!=9 or len(goal)!=9:
    print("Invalid input")
else:
    sol = a_star(initial, goal)
    if sol:
        print("\nSolution Found!")
        print_solution(sol)
    else:
        print("No solution exists.")