class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            root.addWord(w)

        ROWS, COLS = len(board), len(board[0])
        res = set()

        def dfs(r, c, node, path):
            if (
                r < 0 or c < 0 or r >= ROWS or c >= COLS
                or board[r][c] == '*'
                or board[r][c] not in node.children
            ):
                return

            ch = board[r][c]
            board[r][c] = '*'
            node = node.children[ch]
            path += ch

            if node.endOfWord:
                res.add(path)
                node.endOfWord = False  # don't re-add

            dfs(r + 1, c, node, path)
            dfs(r - 1, c, node, path)
            dfs(r, c + 1, node, path)
            dfs(r, c - 1, node, path)

            board[r][c] = ch

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")

        return list(res)