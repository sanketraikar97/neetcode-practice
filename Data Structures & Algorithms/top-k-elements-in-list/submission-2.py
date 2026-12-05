class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_dict={}
        res=[]
        for num in nums:
            if num not in my_dict.keys():
                my_dict[num] = 1
            else:
                my_dict[num]+= 1
        tmp = [(v,k) for k,v in my_dict.items()]
        for i in range(k):
            res.append(max(tmp)[1])
            tmp.remove(max(tmp))
        return res