class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0 # pointer to unique elements so far
        for r in range(1, len(nums)):
            if nums[r] != nums[r-1]:
                k += 1
                nums[k] = nums[r]

        return k + 1
        