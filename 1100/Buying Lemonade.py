import sys

def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx]); idx += 1
        k = int(data[idx]); idx += 1
        a = list(map(int, data[idx:idx+n])); idx += n

        a.sort()

        k0 = k
        prev = 0
        alive = n
        removed = 0

        for x in a:
            diff = x - prev
            gain = diff * alive

            if k <= gain:
                out.append(str(k0 + removed))
                break

            k -= gain
            prev = x
            removed += 1
            alive -= 1

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

# Time Complexity:  O(n log n) per test case - sorting dominates.
# Space Complexity: O(n) due to storing the array.import sys

def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx]); idx += 1
        k = int(data[idx]); idx += 1
        a = list(map(int, data[idx:idx+n])); idx += n

        a.sort()

        k0 = k
        prev = 0
        alive = n
        removed = 0

        for x in a:
            diff = x - prev
            gain = diff * alive

            if k <= gain:
                out.append(str(k0 + removed))
                break

            k -= gain
            prev = x
            removed += 1
            alive -= 1

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

# Time Complexity:  O(n log n) per test case - sorting dominates.
# Space Complexity: O(n) due to storing the array.