class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1]
        ans = []
        pre = 1
        for i in range(1,n):
            pre *= nums[i-1]
            prefix.append(pre)
        suff = 1
        prefix[n-1] = prefix[n-1]*suff
        for i in range(n-1,0,-1):
            suff *= nums[i]
            prefix[i-1] = suff*prefix[i-1]


        return prefix