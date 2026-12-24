import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]; k = data[idx + 1]
        idx += 2
        need = 2 * k

        a = data[idx: idx + 2 * n]
        idx += 2 * n

        cnt1 = [0] * (n + 1)
        cnt2 = [0] * (n + 1)

        for x in a[:n]:
            cnt1[x] += 1
        for x in a[n:]:
            cnt2[x] += 1

        two1, two2, one = [], [], []
        for v in range(1, n + 1):
            if cnt1[v] == 2:
                two1.append(v)
            elif cnt1[v] == 1:
                one.append(v)
            if cnt2[v] == 2:
                two2.append(v)

        l, r = [], []

        i = j = 0
        while len(l) + 2 <= need and i < len(two1) and j < len(two2):
            x = two1[i]; i += 1
            y = two2[j]; j += 1
            l.extend([x, x])
            r.extend([y, y])

        p = 0
        while len(l) < need and p < len(one):
            x = one[p]; p += 1
            l.append(x)
            r.append(x)

        out_lines.append(" ".join(map(str, l[:need])))
        out_lines.append(" ".join(map(str, r[:need])))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(n) per test case
Space Complexity: O(n) including input list + freq lists + l,r
"""