# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.helper(pairs, 0, len(pairs) - 1)
        return pairs

    
    def helper(self, A, start, end):
        # base case: leaf node
        if start >= end:
            return
        
        # recursive case: internal node
        pivot = pairs[end].key
        smaller = start - 1
        for bigger in range(start, end):
            if pairs[bigger].key < pivot:
                smaller += 1
                pairs[bigger], pairs[smaller] = pairs[smaller], pairs[bigger]

        smaller += 1
        pairs[smaller], pairs[end] = pairs[end], pairs[smaller]
        self.helper(A, start, smaller - 1)
        self.helper(A, smaller + 1, end)
        
        