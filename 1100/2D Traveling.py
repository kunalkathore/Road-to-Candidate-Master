import sys
input = sys.stdin.readline

def solve():
    n, k, s, t = map(int, input().split())
    
    # Store coordinates (1-indexed)
    x = [0] * (n + 1)
    y = [0] * (n + 1)
    
    for i in range(1, n + 1):
        x[i], y[i] = map(int, input().split())
    
    # Direct flight cost
    ans = abs(x[s] - x[t]) + abs(y[s] - y[t])
    
    # Minimum distance from s and t to any major city
    mins = 10**30
    mint = 10**30
    
    for i in range(1, k + 1):
        mins = min(mins, abs(x[s] - x[i]) + abs(y[s] - y[i]))
        mint = min(mint, abs(x[t] - x[i]) + abs(y[t] - y[i]))
    
    # Final answer
    ans = min(ans, mins + mint)
    print(ans)


T = int(input())
for _ in range(T):
    solve()

"""
Time Complexity:
- For each test case: O(n + k)
- Overall: O(sum of n over all test cases)

Space Complexity:
- O(n) for coordinate storage
"""