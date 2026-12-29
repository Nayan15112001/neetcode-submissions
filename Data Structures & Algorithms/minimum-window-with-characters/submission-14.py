class Solution:
    def minWindow(self, s: str, t: str) -> str:
        c1 = Counter(t)
        c2 = Counter()
        l = 0
        r = 0
        ansl = -1
        ansr = -1
        temp = len(s)+1
        have = 0
        need = len(c1)

        if len(t)>len(s):
            return ""

        if s == t:
            return s
        
        while r<len(s):
            if s[r] in c1:
                c2[s[r]]+=1
                if c1[s[r]] == c2[s[r]]:
                    have+=1
            while l<=r and have == need:
                if r-l + 1 < temp:
                    temp = r-l + 1
                    ansl = l
                    ansr = r


                if s[l] in c2:
                    c2[s[l]]-=1
                    if c2[s[l]] < c1[s[l]]:
                        have -=1
                l+=1

            r+=1
        if ansl != -1 and ansr != -1:
            return s[ansl:ansr+1]
        else:
            return ""
