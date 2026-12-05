class TimeMap:

    def __init__(self):
        self.store={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []    
        self.store[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        possible_vals=self.store.get(key,[])
        low=0
        high=len(possible_vals)-1
        ans=''
        while low<=high:
            mid = low+(high-low)//2
            if possible_vals[mid][1]<=timestamp:
                ans = possible_vals[mid][0]
                if possible_vals[mid][1]==timestamp:
                    return ans
                low=mid+1
            else:
                high=mid-1
        return ans