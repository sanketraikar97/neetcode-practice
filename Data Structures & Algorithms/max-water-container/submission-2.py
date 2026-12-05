class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        area=0
        while l<r:
            h = min(heights[l],heights[r])
            w = r-l
            area = max(area,w*h)
            if heights[l]<heights[r]:
                l+=1
                while l<r and heights[l]<=heights[l-1]:l+=1
            else:
                r-=1
                while l<r and heights[r]<=heights[r+1]:r-=1
        return area