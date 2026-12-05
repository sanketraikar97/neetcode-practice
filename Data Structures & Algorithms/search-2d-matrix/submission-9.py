class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binary_search(arr,low,high,target):
            while low<=high:
                mid = low+(high-low)//2
                if arr[mid] == target:
                    return True
                elif arr[mid] < target:
                    low=mid+1
                else:
                    high=mid-1
            return False
        n=len(matrix)
        m=len(matrix[0])
        i=0
        j=m-1
        l=0
        h=n-1
        while l<=h:
            mid_r = l+(h-l)//2
            if target >= matrix[mid_r][0] and target <= matrix[mid_r][m-1]:
                return binary_search(matrix[mid_r],0,m-1,target)
            elif target < matrix[mid_r][0]:
                h = mid_r-1
            elif target > matrix[mid_r][m-1]:
                l = mid_r+1
        return False