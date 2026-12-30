class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        n = len(nums)
        
        ans = []
        for i in range(n):
            while len(q)>0 and q[-1][0]<nums[i]:
                q.pop()

            while len(q)>0 and (i-k+1>q[0][1] or q[0][1]>i):
                q.popleft()
            q.append([nums[i],i])
            if i>=k-1:
                ans.append(q[0][0])
        
        print(q)
        return ans
        