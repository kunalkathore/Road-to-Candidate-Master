import sys

def solve():
    input = sys.stdin.readline
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()

        st = []   # indices of unmatched '('
        ans = 0

        for i, ch in enumerate(s):
            c = ch

            # Decide '_' greedily
            if c == '_':
                c = '(' if not st else ')'

            if c == '(':
                st.append(i)
            else:  # ')'
                j = st.pop()
                ans += i - j

        print(ans)

if __name__ == "__main__":
    solve()

"""
Time Complexity: O(n) per test case - one pass, push/pop once per index.
Space Complexity: O(n) for stack; O(1) extra beyond input + stack.
"""