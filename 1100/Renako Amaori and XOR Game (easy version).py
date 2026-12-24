import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out = []

    for _ in range(t):
        n = data[idx]
        idx += 1

        a = data[idx:idx+n]
        idx += n

        x = 0
        for v in a:
            x ^= v

        last = -1
        # read b and compare with stored a
        for i in range(n):
            bi = data[idx]
            idx += 1
            x ^= bi
            if (a[i] ^ bi) != 0:
                last = i

        if x == 0:
            out.append("Tie")
        else:
            # last is 0-based; Ajisai controls even 0-based positions
            out.append("Ajisai" if (last % 2 == 0) else "Mai")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(n) per test case, total O(sum n)
Space Complexity: O(n) for storing array a (input storage)
"""