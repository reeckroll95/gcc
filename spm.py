mnt = []
mdt = []

with open("macro.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

i = 0
n = len(lines)

while i < n:

    if lines[i].startswith("MACRO"):

        parts = lines[i].split()
        macro_name = parts[1]
        params = parts[2:] if len(parts) > 2 else []

        params = [p.replace(",", "") for p in params]

        mnt.append({
            "name": macro_name,
            "param_count": len(params),
            "mdt_index": len(mdt)
        })

        ala = {p: f"#{idx+1}" for idx, p in enumerate(params)}

        header = macro_name + " " + " ".join(ala[p] for p in params)
        mdt.append(header.strip())

        i += 1

        while i < n and lines[i] != "MEND":
            line = lines[i]

            for p, rep in ala.items():
                line = line.replace(p, rep)

            mdt.append(line)
            i += 1

        if i < n:
            mdt.append("MEND")

    i += 1



print("\n--- MNT ---")
print("Index\tName\tParamCount\tMDT Index")
for idx, m in enumerate(mnt, start=1):
    print(f"{idx}\t{m['name']}\t{m['param_count']}\t\t{m['mdt_index']}")

print("\n--- MDT ---")
for idx, line in enumerate(mdt):
    print(f"{idx}\t{line}")