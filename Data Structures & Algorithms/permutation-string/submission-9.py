class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        l = 0
        r = 0
        hmap1 = {}
        hmap2 = {}
        hmap3 = {}
        for s in s1:
            if s not in hmap1:
                hmap1[s] = 1
                hmap2[s] = 0
                hmap3[s] = 0
            else:
                hmap1[s] += 1

        while r<n2:

            if s2[r] in hmap1:
                hmap2[s2[r]] += 1
                while l<r and hmap2[s2[r]]>hmap1[s2[r]]:
                        if s2[l] in hmap2:
                            hmap2[s2[l]] -= 1
                        l+=1
            
            elif s2[r] not in hmap2:
                l = r+1
                hmap2 = hmap3.copy()
            if r-l+1 == n1:
                print(s2[l:r+1])
                return True



            r+=1
                    
        return False