import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l = [float('inf')]*(len(nums)+1)
        count = Counter(nums)
        ans = []
        for num,freq in count.items():
            if l[freq] == float('inf'):
                l[freq] = [num]
            else:
                l[freq].append(num)
        
        for i in range(len(nums),-1,-1):
            while l[i] != float('inf') and l[i] and k>0:
                ans.append(l[i].pop())
                k-=1
            
            if k == 0:
                break

        return ans