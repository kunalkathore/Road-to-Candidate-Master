# Process multiple test cases
for _ in range(int(input())):
    q = int(input())        # Number of queries
    a = []                  # Current array
    cnt = 0                 # Count of inversions in the array

    # Process each query
    for x in map(int, input().split()):
        # Calculate new inversion count if x is appended
        nw_cnt = cnt + (len(a) > 0 and a[-1] > x)

        # Check if appending x keeps the array beautiful
        if nw_cnt == 0 or (nw_cnt == 1 and x <= a[0]):
            a.append(x)      # Append x to the array
            cnt = nw_cnt     # Update inversion count
            print('1', end="")  # Successful append
        else:
            print('0', end="")  # Cannot append, array would not be beautiful
    print()  # New line after each test case

"""
Time Complexity:
- O(q) per test case (each query processed in O(1))
- Overall: O(total sum of q over all test cases)

Space Complexity:
- O(q) for storing the array 'a'
"""