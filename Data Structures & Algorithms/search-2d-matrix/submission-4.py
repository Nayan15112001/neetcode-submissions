class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)-1
        m = len(matrix[0])-1

        i,j,l,r = 0,n,0,m

        while i<=j :
            mid_row = (i+j)//2
            mid_col = (l+r)//2
            if matrix[mid_row][mid_col] == target:
                return True
            elif matrix[mid_row][m] < target:
                i = mid_row+1
                
            elif matrix[mid_row][0] > target:
                j = mid_row-1
            else:
                break
        
        if i>j:
            return False

        while l<=r:
            mid_col = (l+r)//2
            if matrix[mid_row][mid_col] == target:
                return True
            elif matrix[mid_row][mid_col] < target:
                l = mid_col+1
                
            elif matrix[mid_row][mid_col] > target:
                r = mid_col-1
        return False