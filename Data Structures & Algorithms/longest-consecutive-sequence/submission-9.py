import heapq
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        heapq.heapify(nums)
        n = len(nums)
        prev = heapq.heappop(nums)
        temp = 1
        count = 1
        for i in range(len(nums)):
            x = heapq.heappop(nums)
            if x == prev+1:
                temp+=1
            elif x!=prev:
                temp = 1
            count = max(count,temp)
            prev = x

        
        return count
            
