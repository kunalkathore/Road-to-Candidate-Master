import sys

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())

    # Store PolandBall words
    poland = set()
    for _ in range(n):
        poland.add(input().strip())

    # Count common words
    k = 0
    for _ in range(m):
        w = input().strip()
        if w in poland:
            k += 1

    win = (n > m) or (n == m and (k % 2 == 1))
    print("YES" if win else "NO")

if __name__ == "__main__":
    main()

"""
Time Complexity:  O(n + m) — each word is read/processed once.
Space Complexity: O(n) if we consider stored input words, and O(1) extra beyond that.
"""