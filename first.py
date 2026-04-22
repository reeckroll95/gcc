grammar = {
    'S': ['ABCDE'],
    'A': ['a','ε'],
    'B': ['b','ε'],
    'C': ['c'],
    'D': ['d','ε'],
    'E': ['e','ε']   
}
first = {}
def compute_first(symbol):
    if symbol in first:
        return first[symbol]

    if not symbol.isupper():
        return {symbol}

    result = set()

    for prod in grammar[symbol]:
        if prod == 'ε':
            result.add('ε')
            continue

        for char in prod:
            temp = compute_first(char)
            result |= (temp - {'ε'})
            if 'ε' not in temp:
                break
        else:
            result.add('ε')

    first[symbol] = result
    return result

for nt in grammar:
    compute_first(nt)

print("FIRST sets:\n")
for nt in first:
    print(f"FIRST({nt}) = {{ {', '.join(first[nt])} }}")