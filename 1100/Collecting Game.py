def solve():
    n = int(input())
    a = list(map(int, input().split()))

    # Store (value, original_index)
    arr = [(a[i], i) for i in range(n)]
    arr.sort()

    nxt = [0] * n     # nxt[i] = farthest reachable index
    s = [0] * n       # s[i] = accumulated score
    ans = [0] * n     # answer in original order

    for i in range(n):
        if i > 0 and nxt[i - 1] >= i:
            # Reuse previous result
            nxt[i] = nxt[i - 1]
            s[i] = s[i - 1]
        else:
            # Start fresh from arr[i]
            s[i] = arr[i][0] if i == 0 else s[i - 1] + arr[i][0]
            nxt[i] = i

            # Greedily remove further elements
            while nxt[i] + 1 < n and s[i] >= arr[nxt[i] + 1][0]:
                nxt[i] += 1
                s[i] += arr[nxt[i]][0]

        # Store result in original index
        ans[arr[i][1]] = nxt[i]

    # Output answers (excluding the initially removed element)
    print(*[ans[i] for i in range(n)])


t = int(input())
for _ in range(t):
    solve()

"""
Time Complexity:
- Sorting: O(n log n)
- Processing: O(n)
Total: O(n log n) per test case

Space Complexity:
- O(n)
"""