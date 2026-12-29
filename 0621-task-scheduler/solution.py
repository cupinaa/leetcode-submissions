class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        d = {}
        for t in tasks:
            d[t] = d.get(t, 0) + 1
        h = []
        for v in d.values():
            heapq.heappush(h, -v)
        q = deque()
        time = 0
        while h or q:
            time += 1
            if h:
                cnt = heapq.heappop(h) + 1
                if cnt != 0:
                    q.append([cnt, time + n])
            if q and q[0][1] == time:
                heapq.heappush(h, q.popleft()[0])
        return time
