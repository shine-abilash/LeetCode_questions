class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        # Prefix matching
        left = [0] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                left[i + 1] = m + 1
            else:
                j += 1
                left[i + 1] = j

        # Suffix matching
        right = [0] * (n + 1)
        right[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                right[i] = -1
            else:
                right[i] = j
                j -= 1

        # Try replacing each character
        for i in range(n):
            if left[i] < right[i + 1]:
                return True

        return False