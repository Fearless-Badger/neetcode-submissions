#from collections import defaultdict

class TimeMap:

    def __init__(self):
       # key   : value
       # value = [(value, timestamp)]

       # alice : [(happy, 1)]
       self._map = defaultdict(list)       

    def set(self, key: str, value: str, timestamp: int) -> None:
        self._map[key].append(tuple([value, timestamp]))

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        vals = self._map.get(key, [])

        l, r = 0, len(vals)-1
        while l <= r:
            mid = (l+r)//2
            if vals[mid][1] <= timestamp:
                res = vals[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        
        return res


