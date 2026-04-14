class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = []

        n = len(strs[0])
        for i in range(n):
            ch = strs[0][i]
            for j in range(1, len(strs)):
                if (len(strs[j]) >= i+1 and strs[j][i] != ch) or len(strs[j]) < i+1:
                    return "".join(prefix)
            
            prefix.append(ch)

        return "".join(prefix)
        