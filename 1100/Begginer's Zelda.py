import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out = []

    for _ in range(t):
        n = data[idx]
        idx += 1

        degree = [0] * (n + 1)

        # Read n-1 edges
        for _ in range(n - 1):
            u = data[idx]
            v = data[idx + 1]
            idx += 2
            degree[u] += 1
            degree[v] += 1

        leaves = 0
        for i in range(1, n + 1):
            if degree[i] == 1:
                leaves += 1

        out.append(str((leaves + 1) // 2))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n) per test case - degree counting over edges.
Space Complexity: O(n) - degree array (input dominates).
"""