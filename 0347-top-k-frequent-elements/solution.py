class Solution(object):
    def topKFrequent(self, nums, k):
        count = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for number in nums:
            count[number] = count.get(number, 0) + 1

        for n, c in count.items():
            frequency[c].append(n)

        result = []
        for i in range(len(frequency) - 1,0,-1):
            for number in frequency[i]:
                result.append(number)
                if len(result) == k:
                    return result
