class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        m = len(heights)
        i = m-1
        res_r=[]
        right=[]
        while i >= 0:
            count = len(right)
            if count == 0:
                res_r.append(m)
            elif count > 0  and heights[right[count-1]] < heights[i]:
                res_r.append(right[count-1])
            else:
                while count > 0 and heights[right[count-1]] >= heights[i]:
                    right.pop()
                    count -= 1
                if count == 0:
                    res_r.append(m)
                elif count > 0 and heights[right[count-1]] < heights[i]:
                    res_r.append(right[count-1])
            right.append(i)
            i -= 1
        
        i = 0
        res_l=[]
        left=[]
        while i < m:
            count = len(left)
            if count == 0:
                res_l.append(-1)
            elif count > 0  and heights[left[count-1]] < heights[i]:
                res_l.append(left[count-1])
            else:
                while count > 0 and heights[left[count-1]] >= heights[i]:
                    left.pop()
                    count -= 1
                if count == 0:
                    res_l.append(-1)
                elif count > 0 and heights[left[count-1]] < heights[i]:
                    res_l.append(left[count-1])
            left.append(i)
            i += 1
        
        max_area = float('-inf')
        for j in range(m):
            width = res_r[m-j-1] - res_l[j] - 1
            max_area = max(max_area, width*heights[j])
        return max_area