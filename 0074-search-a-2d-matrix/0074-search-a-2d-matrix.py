class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        left=0
        right=m*n-1
        while left<=right:
            mid=(left+right)//2
            rows=mid//n
            cols=mid%n
            if matrix[rows][cols]==target:
                return True
            elif matrix[rows][cols]<target:
                left=mid+1
            else:
                right=mid-1
        return False
                
        