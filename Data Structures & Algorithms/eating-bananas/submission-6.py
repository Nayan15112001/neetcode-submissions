class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def consume(piles,rate):
            l = 0
            n = len(piles)
            hours = 0
            while l<n:
                if piles[l]<rate:
                    hours+=1
                else:
                    quo = piles[l]//rate
                    rem = piles[l] % rate
                    if rem > 0:
                        hours += quo + 1
                    else:
                        hours += quo
                l+=1
            print(hours)
            if hours<=h:
                return True
            return False
        
        ans = max(piles)
        l = 1
        r = max(piles)
        temp = None

        

        while l<=r:
            mid = (l+r)//2
            temp = consume(piles,mid)
            if temp:
                ans = min(ans,mid)
                r = mid-1
            else :
                l = mid+1

        return ans