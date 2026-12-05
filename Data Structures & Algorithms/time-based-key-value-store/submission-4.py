class TimeMap:

    def __init__(self):
        self.datastore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.datastore.setdefault(key,[]).append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        options = self.datastore.get(key,[])
        if not options: return ''
        left,right = 0,len(options)-1
        if timestamp < options[left][0]: return ''
        if timestamp > options[right][0]: return options[right][1]
        while left <= right:
            mid = (left+right)//2
            if options[mid][0] < timestamp: left = mid + 1
            elif options[mid][0] > timestamp: right = mid - 1
            else:
                return options[mid][1]
        return options[right][1]