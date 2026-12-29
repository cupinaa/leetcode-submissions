class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        h = []
        for n in nums:
            heapq.heappush(h, -n)
        while k - 1:
            heapq.heappop(h)
            k -= 1
        return -h[0]


        
