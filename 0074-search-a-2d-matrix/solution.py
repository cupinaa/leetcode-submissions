class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        fr = 0
        lr = len(matrix) - 1
        while lr >= fr:
            mr = (lr + fr) // 2
            if target < matrix[mr][0]:
                lr = mr - 1
            elif target > matrix[mr][-1]:
                fr = mr + 1
            else:
                return self.find(matrix[mr], target)
        return False

    def find(self, target_row, target):
        l = 0
        r = len(target_row) - 1
        while r >= l:
            m = (r + l) // 2
            if target == target_row[m]:
                return True
            elif target < target_row[m]:
                r = m - 1
            else:
                l = m + 1
        return False

