import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]
        idx += 1

        # b[0]=b[n]=0, read b[1..n-1]
        b = [0] * (n + 1)
        for i in range(1, n):
            b[i] = data[idx]
            idx += 1

        # Construct a[i] = b[i-1] | b[i] (1-indexed)
        a = [0] * (n + 1)
        for i in range(1, n + 1):
            a[i] = b[i - 1] | b[i]

        # Verify
        ok = True
        for i in range(1, n):
            if (a[i] & a[i + 1]) != b[i]:
                ok = False
                break

        if not ok:
            out_lines.append("-1")
        else:
            out_lines.append(" ".join(str(a[i]) for i in range(1, n + 1)))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n) per test case - linear build + linear verification.
Space Complexity: O(n) - storing arrays b and a.
"""