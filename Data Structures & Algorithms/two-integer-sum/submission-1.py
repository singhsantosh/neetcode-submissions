class Solution:
    # T(n) : O(n)
    # S(n) : O(n)
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = {} # k(num): v(index)

        for i, num in enumerate(nums):
            complement = target - num
            if complement in freq:
                return [freq[complement] , i]
            freq[num] = i




        

        