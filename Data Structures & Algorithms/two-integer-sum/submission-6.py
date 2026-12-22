class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}
        for i in range(len(nums)):
            hmap[nums[i]] = i

        for i in range(len(nums)):
            x = target-nums[i]
            if x in hmap and hmap[x]!=i:
                return [i,hmap[x]]

        
        