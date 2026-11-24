class TimeMap:

    def __init__(self):
        self.data = {}
        self.last_timestamp = 0

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        self.data[key].append((value, timestamp))
        self.last_timestamp = max(self.last_timestamp, timestamp)
        

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        res = ""
        if key not in self.data:
            return ""
        key_list = self.data[key]
        r = len(key_list) - 1
        while r >= l:
            m = (r + l) // 2
            if key_list[m][1] == timestamp:
                return key_list[m][0]
            elif key_list[m][1] < timestamp:
                l = m + 1
                res = key_list[m][0]
            else:
                r = m - 1
        return res
            



# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)
