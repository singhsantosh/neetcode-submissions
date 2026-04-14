# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        def helper(pairs, start, end):
            # base case : work done by leaf node
            if start >= end:
                return
            
            # recursive case : work done by internal node
            mid = start + (end - start) // 2
            helper(pairs, start, mid)
            helper(pairs, mid + 1, end)

            # merge the two half
            aux = []
            i = start
            j = mid + 1
            while i <= mid and j <= end:
                if pairs[i].key <= pairs[j].key: # equal in <= takes care of stability
                    aux.append(pairs[i])
                    i += 1
                else: 
                    aux.append(pairs[j])
                    j += 1

            # gather phase
            while i <= mid:
                aux.append(pairs[i])
                i += 1

            while j <= end:
                aux.append(pairs[j])
                j += 1

            pairs[start: end + 1] = aux

        helper(pairs, 0, len(pairs) - 1)
        return pairs
