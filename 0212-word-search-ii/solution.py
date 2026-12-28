class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False


class Solution:

    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for c in w:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.end = True

        visit = set()
        res = []

        def dfs(r, c, node, word):
            if (
                r < 0
                or c < 0
                or r >= len(board)
                or c >= len(board[0])
                or (r, c) in visit
                or board[r][c] not in node.children
            ):
                return
            visit.add((r, c))
            parent = node
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.end:
                res.append(word)
                node.end = False
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            visit.remove((r, c))
            if not node.children and not node.end:
                del parent.children[board[r][c]]
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                dfs(r, c, root, "")
        return res


