import sys
import math

def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]
        idx += 1
        a = data[idx:idx + n]
        idx += n

        # x = global minimum
        x = min(a)

        # Remove exactly one occurrence of x, then gcd all remaining multiples of x
        removed_one_x = False
        g = 0
        for v in a:
            if v == x and not removed_one_x:
                removed_one_x = True
                continue
            if v % x == 0:
                g = math.gcd(g, v)

        out_lines.append("Yes" if g == x else "No")

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n log A) per test case — scanning + gcd operations.
Space Complexity: O(n) including input list; O(1) extra space beyond input.
"""