class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}
        for i in range(len(nums)):
            hmap[i] = nums[i]

        for i in range(len(nums)):
            x = target-nums[i]
            for k,v in hmap.items():
                if x == v and i!=k:
                    return [i,k]
        
        