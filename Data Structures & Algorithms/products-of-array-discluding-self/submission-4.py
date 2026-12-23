class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1]
        suffix = [1]
        ans = []
        pre = 1
        for i in range(1,n):
            pre *= nums[i-1]
            prefix.append(pre)
        suff = 1
        rev_nums = nums[::-1]
        for i in range(1,n):
            suff *= rev_nums[i-1]
            suffix.append(suff)
        suffix_rev = suffix[::-1]

        for i in range(n):
            ans.append(prefix[i]*suffix_rev[i])

        return ans