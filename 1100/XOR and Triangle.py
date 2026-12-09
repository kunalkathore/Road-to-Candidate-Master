import sys

def solve():
    data = sys.stdin.read().strip().split()
    t = int(data[0])
    idx = 1

    out = []
    for _ in range(t):
        x = int(data[idx])
        idx += 1

        msb = x.bit_length() - 1  # highest set bit index

        set_bit = -1
        zero_bit = -1

        # Find a set bit below MSB
        for b in range(msb):
            if (x >> b) & 1:
                set_bit = b
                break

        # Find a zero bit below MSB
        for b in range(msb):
            if ((x >> b) & 1) == 0:
                zero_bit = b
                break

        if set_bit == -1 or zero_bit == -1:
            out.append("-1")
        else:
            y = (1 << set_bit) | (1 << zero_bit)
            out.append(str(y))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(log x) per test case — scanning bits up to MSB.
Space Complexity: O(1) extra beyond input; input read into list (O(t)).
"""