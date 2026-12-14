class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l,r=0,len(matrix)-1
        rl=len(matrix[0])-1
        while l<=r:
            m=l+(r-l)//2
            if matrix[m][0]>target:
                r=m-1
            elif matrix[m][rl]<target:
                l=m+1
            else:
                break
         
        l,r=0,rl
        row=m
        while l<=r:
            m=l+(r-l)//2
            if matrix[row][m]>target:
                r=m-1
            elif matrix[row][m]<target:
                l=m+1
            else:
                return True
        return False

        