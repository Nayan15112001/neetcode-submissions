class Solution:
    def minWindow(self, s: str, t: str) -> str:
        c1 = Counter()
        c2 = Counter(t)
        have = 0
        need = len(c2)
        l,ans_l = 0,-1
        r,ans_r = 0,-1
        x= 0
        temp_len = len(s)
        n = len(s)
        while r<n:
            if s[r] in c2:
                c1[s[r]]+=1
                if c1[s[r]] == c2[s[r]]:
                    have+=1
            while l<=r and have == need:
                if s[l] in c1:
                    c1[s[l]]-=1
                    if c1[s[l]] < c2[s[l]]:
                        have-=1
                
                x = r-l+1

                if x<=temp_len:
                    temp_len = x
                    ans_l =l
                    ans_r = r
                l+=1
        
            r+=1
        
        if ans_l!=-1 and ans_r!=-1:
            return s[ans_l:ans_r+1]
        else:
            return ""
            
