import math

A = "ACGT"


def tr(s):
    c = {a: {b: 0 for b in A} for a in A}
    for x, y in zip(s, s[1:]):
        c[x][y] += 1
    return {a: {b: c[a][b] / max(sum(c[a].values()), 1) for b in A} for a in A}


def log2r(p, b):
    if p == 0 and b == 0:
        return float("nan")
    if b == 0:
        return 69
    if p == 0:
        return -69
    return math.log2(p / b)


# s0 = input("s0: ").strip().upper()
# s1 = input("s1: ").strip().upper()
s0 = "ACGTATCGATTCGATATCATACACGTAT"
s1 = "ACGTAATCCTATCTTACTATTCTACTCAGTCCC"

p, b = tr(s0), tr(s1)

llm = {a: {x: log2r(p[a][x], b[a][x]) for x in A} for a in A}


def show(name, m):
    print(name)
    print("  " + "".join(f"{x:>8}" for x in A))
    for a in A:
        print(a + " " + "".join(f"{'-' if math.isnan(m[a][x]) else round(m[a][x], 3):>8}" for x in A))
    print()


show("Tr+", p)
show("Tr-", b)
show("LLM", llm)