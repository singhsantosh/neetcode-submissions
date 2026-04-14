class Solution:
    # T(n) = O(n)
    # S(n) = O(n)
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False
            
        