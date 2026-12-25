class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hmap = {}
        seen = set(nums)
        count = 0
        for num in seen:
            if num-1 not in seen:
                next = num+1
                temp = 1
                while next in seen:
                    temp+=1
                    next+=1
                count = max(count,temp)
        return count
