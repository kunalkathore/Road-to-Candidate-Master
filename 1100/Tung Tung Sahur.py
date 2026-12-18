import sys

def build_blocks(x: str):
    blocks = []
    n = len(x)
    i = 0
    while i < n:
        c = x[i]
        j = i
        while j < n and x[j] == c:
            j += 1
        blocks.append((c, j - i))
        i = j
    return blocks

def solve():
    data = sys.stdin.read().strip().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        p = data[idx]
        s = data[idx + 1]
        idx += 2

        n, m = len(p), len(s)

        # Max possible length after doubling every character
        if m > 2 * n:
            out.append("NO")
            continue

        bp = build_blocks(p)
        bs = build_blocks(s)

        if len(bp) != len(bs):
            out.append("NO")
            continue

        ok = True
        for (cp, ap), (cs, as_len) in zip(bp, bs):
            if cp != cs:
                ok = False
                break
            if as_len < ap or as_len > 2 * ap:
                ok = False
                break

        out.append("YES" if ok else "NO")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

# Time Complexity: O(|p| + |s|)
# Space Complexity: O(|p| + |s|)