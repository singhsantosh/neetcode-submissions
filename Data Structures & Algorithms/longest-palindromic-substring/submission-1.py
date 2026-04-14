class Solution:

    
    def is_palindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        
        return True
    # T(n) : O(n^3)
    # S(n) : O(1)
    def longestPalindrome(self, s: str) -> str:
        longest_pal = ""
        len_of_longest_pal = 0

        n = len(s)
        for i in range(n):
            for j in range(i, n):
                if self.is_palindrome(s, i, j) and j - i + 1 > len_of_longest_pal:
                    len_of_longest_pal = j - i + 1
                    longest_pal = s[i:j+1]


        return "".join(longest_pal)
        