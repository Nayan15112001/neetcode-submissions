class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans = []
        for i in range(len(nums)):
            if i>0  and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            print(target)
            l = i+1
            r = len(nums)-1
            while l<r:
                if nums[l] + nums[r] == target:
                    ans.append([nums[l],nums[r],nums[i]])
                    l+=1
                    while l>0 and l<r and nums[l] == nums[l-1]:
                        l+=1
                elif nums[l] + nums[r] > target:
                    r-=1
                else:
                    l+=1
        
        return ans