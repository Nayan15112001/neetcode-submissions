class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)-1
        m = len(matrix[0])-1

        i,j,l,r = 0,n,0,m

        while i<=j and l<=r:
            mid_row = (i+j)//2
            mid_col = (l+r)//2
            if matrix[mid_row][mid_col] == target:
                return True
            elif matrix[mid_row][mid_col] > target:
                if mid_col-1<0:
                    j-=1
                    r = m
                else:
                    r = mid_col-1
            else:
                if mid_col+1>m:
                    i+=1
                    l = 0
                else:
                    l = mid_col + 1

        return False