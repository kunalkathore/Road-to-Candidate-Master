import sys

MOD = 10**9 + 7

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1
    out_lines = []

    for _ in range(t):
        n = data[idx]
        k = data[idx + 1]
        idx += 2

        # Read array and sum
        sum_all = 0
        cur = 0
        best = 0

        for i in range(n):
            val = data[idx + i]
            sum_all += val

            # Kadane with empty subarray allowed
            cur = max(0, cur + val)
            best = max(best, cur)

        idx += n

        sum_mod = sum_all % MOD
        best_mod = best % MOD

        # answer = sum + (2^k - 1) * best
        pow2 = pow(2, k, MOD)
        geom = (pow2 - 1) % MOD
        ans = (sum_mod + best_mod * geom) % MOD
        out_lines.append(str(ans))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n) per test case — Kadane is linear; plus O(log k) via modular pow.
Space Complexity: O(n) if we consider input storage, and O(1) extra space beyond input.
"""