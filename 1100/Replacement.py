import sys

def solve():
    n = int(sys.stdin.readline().strip())
    s = sys.stdin.readline().strip()
    r = sys.stdin.readline().strip()

    cnt0 = s.count('0')
    cnt1 = n - cnt0

    # Perform n-1 operations
    for i in range(n - 1):
        # Need both digits to have an adjacent unequal pair somewhere
        if cnt0 == 0 or cnt1 == 0:
            print("NO")
            return

        # Update counts based on produced bit r[i]
        if r[i] == '0':
            cnt1 -= 1
        else:
            cnt0 -= 1

    print("YES")

def main():
    t = int(sys.stdin.readline().strip())
    for _ in range(t):
        solve()

if __name__ == "__main__":
    main()

"""
Time Complexity:  O(n) per test case — counting + single scan over r.
Space Complexity: O(1) extra space other than input.
"""