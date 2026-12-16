import sys

def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]; m = data[idx + 1]
        idx += 2

        # Build Fibonacci up to f[n+1]
        f = [0] * (n + 2 + 1)
        f[1] = 1
        f[2] = 2
        for i in range(3, n + 2):
            f[i] = f[i - 1] + f[i - 2]

        fn = f[n]
        fn1 = f[n + 1]

        ans_chars = []
        for _ in range(m):
            w = data[idx]; l = data[idx + 1]; h = data[idx + 2]
            idx += 3
            d0, d1, d2 = sorted((w, l, h))

            if d0 >= fn and d2 >= fn1:
                ans_chars.append('1')
            else:
                ans_chars.append('0')

        out_lines.append(''.join(ans_chars))

    sys.stdout.write('\n'.join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(m) per test case — constant work per box (sort 3 values + check).
Space Complexity: O(1) extra space beyond input (excluding input storage).
"""