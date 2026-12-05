class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low=0
        high,n=len(matrix)-1,len(matrix[0])-1
         
        while low <= high:
            mid = (low+high)//2
            first = matrix[mid][0]
            last = matrix[mid][n]
            if first <= target and target <= last:
               #run binary search
                st,end = 0,n
                while st <= end:
                    key = (st+end)//2
                    if matrix[mid][key] == target: return True
                    elif matrix[mid][key] < target: st = key+1
                    else: end = key-1
                return False
            elif first > target: high = mid-1
            elif last < target: low = mid+1
        return False