class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack,max_area = [],0
        heights.append(-1)
        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                height = heights[stack.pop()]
                L = stack[-1] if stack else -1
                R = i
                max_area = max(max_area,height*(R-L-1))
            stack.append(i)
        # while stack:
        #     height = heights[stack.pop()]
        #     L = stack[-1] if stack else -1
        #     R = len(heights)
        #     max_area = max(max_area,height*(R-L-1))
        return max_area