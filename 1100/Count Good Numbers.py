import sys

PRIMES = [2, 3, 5, 7]

def good_upto(x: int) -> int:
    if x <= 0:
        return 0

    bad = 0
    # Inclusion–exclusion over non-empty subsets of {2,3,5,7}
    for mask in range(1, 1 << 4):
        prod = 1
        bits = 0
        for i in range(4):
            if (mask >> i) & 1:
                prod *= PRIMES[i]
                bits += 1

        term = x // prod
        if bits % 2 == 1:
            bad += term
        else:
            bad -= term

    return x - bad

def solve():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        l = int(data[idx]); r = int(data[idx + 1])
        idx += 2
        out.append(str(good_upto(r) - good_upto(l - 1)))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(15) per test case - inclusion-exclusion over 4 primes.
Space Complexity: O(1) extra space.
"""