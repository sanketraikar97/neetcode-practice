class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        
        n=len(nums1)
        m=len(nums2)
        left_count = (n+m+1)//2
        low = -1
        high= n-1

        while low<=high:
            mid = low+(high-low)//2
            cut = left_count-mid-2
            left_n1 = nums1[mid] if mid>=0 else float('-inf')
            # left_n2 = nums2[cut] if 0<=cut<m else float('-inf')
            left_n2 = nums2[cut] if cut>=0 else float('-inf')
            right_n1 = nums1[mid+1] if mid+1<n else float('inf')
            right_n2 = nums2[cut+1] if cut+1<m else float('inf')
            if left_n1>right_n2:
                high=mid-1
            elif left_n2>right_n1:
                low=mid+1
            else:
                if (n+m) % 2 == 0:
                    return ( max(left_n1,left_n2) + min(right_n1,right_n2) )/2
                else:
                    return max(left_n1,left_n2)