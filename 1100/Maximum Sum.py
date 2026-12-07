def maximum_sum(arr, k):
    arr.sort()
    n = len(arr)

    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]

    answer = 0

    for left_ops in range(k + 1):
        left_removed = 2 * left_ops
        right_removed = k - left_ops
        right_index = n - right_removed

        current_sum = prefix[right_index] - prefix[left_removed]
        answer = max(answer, current_sum)

    return answer


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    print(maximum_sum(arr, k))

# Time Complexity: O(n log n) (sorting dominates; prefix sum building and all checks are linear)
# Space Complexity: O(n) (for the prefix sum array)