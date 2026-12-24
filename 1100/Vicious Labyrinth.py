# Number of test cases
for test_case in range(int(input())):
    n, k = [int(_) for _ in input().split()]  # n = number of cells, k = number of teleports

    if k % 2 == 0:  # Even k
        # First n-2 cells point to n-1
        for i in range(n-2):
            print(n-1, end=' ')
        # Second last cell points to n
        print(n, end=' ')
        # Last cell points to n-1
        print(n-1)
    else:  # Odd k
        # First n-2 cells point to n
        for i in range(n-2):
            print(n, end=' ')
        # Second last cell points to n
        print(n, end=' ')
        # Last cell points to n-1
        print(n-1)

"""
Time Complexity:
- O(n) per test case (iterating over n-2 cells)
- Overall: O(total sum of n over all test cases)

Space Complexity:
- O(1), no extra storage used
"""