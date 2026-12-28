class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 1
        n = len(s)
        l,r =0,0
        if n == 0:
            return 0
        hashset = set()
        while r<n:
            if s[r] not in hashset:
                hashset.add(s[r])
                ans = max(ans,len(hashset))
                r+=1
            else:
                hashset.remove(s[l])
                l+=1
                
        return ans
