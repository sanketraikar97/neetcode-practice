class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right = len(heights)-1
        currmax = 0
        while left<right:
            if heights[left]<heights[right]:
                area = heights[left]*(right-left)
                currmax = max(currmax,area)
                left+=1
            elif heights[right]<heights[left]:
                area = heights[right]*(right-left)
                currmax = max(currmax,area)
                right-=1
            else:
                area = heights[right]*(right-left)
                currmax = max(currmax,area)
                left+=1

        return currmax