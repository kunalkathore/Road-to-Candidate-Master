import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out = []

    for _ in range(t):
        n = data[idx]
        k = data[idx + 1]
        idx += 2

        sigS = [0] * n
        sigT = [0] * n

        for i in range(n):
            x = data[idx]
            idx += 1
            r = x % k
            sigS[i] = min(r, k - r)

        for i in range(n):
            x = data[idx]
            idx += 1
            r = x % k
            sigT[i] = min(r, k - r)

        sigS.sort()
        sigT.sort()

        out.append("YES" if sigS == sigT else "NO")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n log n) per test case - sorting the signature arrays.
Space Complexity: O(n) for signature arrays.
"""