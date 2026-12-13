import sys

def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx]); idx += 1
        s = data[idx].decode(); idx += 1

        seen = [False] * 26
        distinct = 0
        ans = 0

        for ch in s:
            c = ord(ch) - ord('a')
            if not seen[c]:
                seen[c] = True
                distinct += 1
            ans += distinct

        out.append(str(ans))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n) per test case - one pass over the string.
Space Complexity: O(1) extra space - 26 booleans (excluding input storage).
"""