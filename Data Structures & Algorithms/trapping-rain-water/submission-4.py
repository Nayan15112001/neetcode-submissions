class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        # left = [0]*n
        # left[0] = height[0]
        # right = [0]*n
        # right[n-1] = height[n-1]
        # area = 0
        # for i in range(1,n):
        #     left[i] = max(height[i],left[i-1])
            
        # for i in range(n-2,-1,-1):
        #     right[i] = max(height[i],right[i+1])

        # for i in range(n):
        #     x = min(left[i],right[i])-height[i]
        #     if x>0:
        #         print(x)
        #         area += x

        area = 0
        l = 0
        r = n-1
        leftmax = height[0]
        rightmax= height[n-1]
        while l<r:
            leftmax = max(leftmax,height[l])
            rightmax = max(rightmax,height[r])
            
            if rightmax>leftmax:
                area += leftmax-height[l]
                l+=1
            elif leftmax>rightmax:
                area += rightmax-height[r]
                r-=1
            else:
                area += leftmax-height[l]
                l+=1
        return area
