LC = 0
symtab = []
littab = []

def add_symbol(name):
    for s in symtab:
        if s['name'] == name:
            return s['no']
    symtab.append({'no': len(symtab)+1, 'name': name, 'addr': LC})
    return len(symtab)

def add_literal(lit):
    littab.append({'no': len(littab)+1, 'lit': lit, 'addr': None})

def assign_literals():
    global LC
    for l in littab:
        if l['addr'] is None:
            l['addr'] = LC
            LC += 2

print("Intermediate Code:\n")

with open("input.txt") as f:
    for line in f:
        parts = line.strip().split()

        if not parts:
            continue

        if parts[0] == "START":
            LC = int(parts[1])

        elif parts[0] == "END":
            assign_literals()
            break

        elif parts[0] == "LTORG":
            assign_literals()

        elif len(parts) >= 2 and parts[1] == "DB":
            add_symbol(parts[0])
            LC += 1

        elif ":" in parts[0]:
            label = parts[0][:-1]
            add_symbol(label)

            if parts[1] == "ADD":
                sym_no = add_symbol(parts[2])
                print(f"(IS,23) (01) (S,{sym_no:02d})")
                LC += 2

        elif parts[0].startswith("="):
            add_literal(parts[0])

print("\nSymbol Table:")
for s in symtab:
    print(s['no'], s['name'], s['addr'])

print("\nLiteral Table:")
for l in littab:
    print(l['no'], l['lit'], l['addr'])