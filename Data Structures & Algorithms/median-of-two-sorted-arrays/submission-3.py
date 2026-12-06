class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)>len(nums2):
            x = nums1
            nums1 = nums2
            nums2 = x
        m,n= len(nums1),len(nums2)
        if (m+n) % 2 == 0: half = (m+n)//2
        else: half = (m+n+1)//2

        low=0
        high = m 

        while low <= high:
            cut1 = (low+high)//2
            cut2 = half-cut1
            left1 = nums1[cut1-1] if cut1 > 0 else float('-inf')
            right1 = nums1[cut1] if cut1 < m else float('inf')
            # if cut1 == 0:
            #     left1 = float('-inf')
            #     right1 = nums1[cut1]                    
            # elif cut1 == len(nums1):
            #     left1 = nums1[cut1-1]
            #     right1 = float('inf')
            # else:
            #     left1 = nums1[cut1-1]
            #     right1 = nums1[cut1]
            
            left2 = nums2[cut2-1] if cut2 > 0 else float('-inf')
            right2 = nums2[cut2] if cut2 < n else float('inf')
            # if cut2 == 0:
            #     left2 = float('-inf')
            #     right2 = nums2[cut2]                    
            # elif cut2 == len(nums2):
            #     left2 = nums2[cut2-1]
            #     right2 = float('inf')
            # else:
            #     left2 = nums2[cut2-1]
            #     right2 = nums2[cut2]
            if left1 <= right2 and left2 <= right1:
                if (m+n) % 2 == 0: return (max(left1,left2)+min(right1,right2))/2
                else: return max(left1,left2)
            elif left1 > right2: high = cut1-1
            elif left2 > right1: low = cut1+1
            