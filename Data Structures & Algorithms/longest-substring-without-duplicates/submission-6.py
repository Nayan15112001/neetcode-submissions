class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 1
        n = len(s)
        l,r = 0 , 1
        if n == 0:
            return 0
        while r<n:
            if s[r] not in s[l:r]:
                ans = max(ans,len(s[l:r+1]))
                r+=1
            else:
                l+=1
            
        return ans
