class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        freq_t = {}
        for ch in s:
            freq_s[ch] = freq_s.get(ch, 0) + 1
        for ch in t:
            if ch in freq_s:
                freq_s[ch] -= 1
            else:
                return False
        
        for k, v in freq_s.items():
            if v != 0:
                return False

        return True
        