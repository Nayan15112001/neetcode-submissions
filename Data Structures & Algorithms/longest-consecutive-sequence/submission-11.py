import heapq
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hmap = {}
        seen = set()
        count = 0
        for i in range(len(nums)):
            seen.add(nums[i])
        i = 0
        for num in seen:
            print(num)
            if num-1 not in seen:
                next = num+1
                temp = 1
                while next in seen:
                    temp+=1
                    next+=1
                count = max(count,temp)
            i+=1
        return count
