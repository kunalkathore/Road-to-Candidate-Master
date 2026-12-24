import sys

def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        k = int(data[idx]); x = int(data[idx + 1])
        idx += 2

        half = 1 << k
        total = half * 2
        y = total - x

        ops = []  # reverse order

        while x != half:
            if x > y:
                ops.append(2)
                x = x - y
                y = y * 2
            else:
                ops.append(1)
                y = y - x
                x = x * 2

        out.append(str(len(ops)))
        if not ops:
            out.append("")  # empty line for operations
        else:
            out.append(" ".join(map(str, ops[::-1])))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(k) per test case - at most k backtracking steps.
Space Complexity: O(k) for storing the operations.
"""