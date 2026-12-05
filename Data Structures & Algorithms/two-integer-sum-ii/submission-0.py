class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start=0
        end=len(numbers)-1
        while start<end:
            num = target-numbers[end]
            if numbers[start]<num:
                start+=1
            elif numbers[start]==num:
                break
            else:
                end-=1
        return([start+1,end+1])