import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        ans = []
        heap = [(-1*freq,num) for num,freq in count.items()]
        heapq.heapify(heap)
        for i in range(k):
            freq,num = heapq.heappop(heap)
            ans.append(num)

        return ans