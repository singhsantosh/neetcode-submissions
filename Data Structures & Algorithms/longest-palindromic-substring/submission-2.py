class Solution:

    def longestPalindrome(self, s: str) -> str:
        res = s[0]
        reslen = 1

        n = len(s)

        for i in range(n):
            l, r = i - 1, i + 1
            while l > -1 and r < n and s[l] == s[r]:
                if r - l + 1 > reslen:
                    reslen = r - l + 1
                    res = s[l: r + 1]
                l -= 1
                r += 1

            l, r = i, i + 1
            while l > -1 and r < n and s[l] == s[r]:
                if r - l + 1 > reslen:
                    reslen = r - l + 1
                    res = s[l: r + 1]
                l -= 1
                r += 1
            

        return "".join(res)
        