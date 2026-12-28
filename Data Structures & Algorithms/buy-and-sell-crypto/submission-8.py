class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        i = 0
        temp , ans = 0,0
        while i<n:
            if i+1<n and prices[i+1]<prices[i]:
                i+=1
            else:
                j = i+1
                while j <n and prices[i]<prices[j]:
                    temp = prices[j]-prices[i]
                    ans = max(ans,temp)
                    j+=1
                i = j
        return ans
