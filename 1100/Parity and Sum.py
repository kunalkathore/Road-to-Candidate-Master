t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    evens = []
    max_odd = -1

    for x in arr:
        if x % 2 == 0:
            evens.append(x)
        else:
            max_odd = max(max_odd, x)

    # If all same parity
    if not evens or max_odd == -1:
        print(0)
        continue

    evens.sort()
    operations = 0
    extra_used = False

    for e in evens:
        if e < max_odd:
            max_odd += e
            operations += 1
        else:
            if not extra_used:
                max_odd += evens[-1]
                extra_used = True
                operations += 1
            max_odd += e
            operations += 1

    print(operations)

"""
Time Complexity:  O(n log n) per test case.
Space Complexity: O(n) for storing input and even elements.
"""