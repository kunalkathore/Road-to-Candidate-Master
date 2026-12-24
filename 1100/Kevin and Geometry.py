import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]
        idx += 1
        a = data[idx:idx+n]
        idx += n

        a.sort()

        # Collect disjoint equal pairs
        pairs = []
        i = 0
        while i + 1 < n:
            if a[i] == a[i + 1]:
                pairs.append(a[i])
                i += 2
            else:
                i += 1

        if len(pairs) >= 2:
            out_lines.append(f"{pairs[0]} {pairs[0]} {pairs[1]} {pairs[1]}")
            continue

        if len(pairs) == 0:
            out_lines.append("-1")
            continue

        # Exactly one pair: legs length c
        c = pairs[0]

        # Remove exactly two occurrences of c
        rem = []
        removed = 0
        for x in a:
            if x == c and removed < 2:
                removed += 1
            else:
                rem.append(x)

        # Find adjacent bases with difference < 2c
        found = False
        limit = 2 * c
        for j in range(len(rem) - 1):
            if rem[j + 1] - rem[j] < limit:
                out_lines.append(f"{c} {c} {rem[j]} {rem[j+1]}")
                found = True
                break

        if not found:
            out_lines.append("-1")

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(n log n) per test case - sorting dominates.
Space Complexity: O(n) for storing the array and temporary lists.
"""