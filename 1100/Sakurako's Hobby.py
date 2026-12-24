import sys

def solve():
    input = sys.stdin.readline
    t = int(input())
    for _ in range(t):
        n = int(input().strip())
        p_list = list(map(int, input().split()))
        s = input().strip()

        # 1-index p
        p = [0] + p_list

        # Build isBlack for numbers
        is_black = [0] * (n + 1)
        for i in range(1, n + 1):
            if s[i - 1] == '0':
                is_black[p[i]] = 1

        vis = [0] * (n + 1)
        ans = [0] * (n + 1)

        for i in range(1, n + 1):
            if vis[i]:
                continue

            cycle = []
            cur = i
            while not vis[cur]:
                vis[cur] = 1
                cycle.append(cur)
                cur = p[cur]

            black_count = 0
            for node in cycle:
                black_count += is_black[node]

            for node in cycle:
                ans[node] = black_count

        print(*ans[1:])

if __name__ == "__main__":
    solve()

"""
Time Complexity:  O(n) (building isBlack array, cycle processing, counting + assigning).
Space Complexity: O(n) (arrays p, isBlack, vis, ans).
"""