class Solution(object):
    def isValidSudoku(self, board):
        rows = [set() for _ in range(len(board))]
        cols = [set() for _ in range (len(board[0]))]
        set_directory = {}
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == ".":
                    continue
                if (r//3, c//3) not in set_directory:
                    set_directory[(r//3, c//3)] = set()
                
                if board[r][c] in set_directory[(r//3, c//3)] or board[r][c] in rows[r] or board[r][c] in cols[c]:
                    return False
                else:
                    set_directory[(r//3, c//3)].add(board[r][c])
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
        return True
