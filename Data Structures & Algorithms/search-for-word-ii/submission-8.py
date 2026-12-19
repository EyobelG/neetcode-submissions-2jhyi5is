from collections import Counter

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])

        # 1. Count board characters to skip impossible words and orient rarer end first
        board_cnt = Counter(ch for row in board for ch in row)

        trie = {}
        for w in words:
            w_cnt = Counter(w)
            if any(w_cnt[ch] > board_cnt[ch] for ch in w_cnt):
                continue

            # Insert reversed if the last char is rarer than the first char
            word = w[::-1] if board_cnt[w[0]] > board_cnt[w[-1]] else w
            node = trie
            for ch in word:
                if ch not in node:
                    node[ch] = {}
                node = node[ch]
            node['$'] = w  # always store the original orientation

        res = []

        def dfs(r, c, parent):
            ch = board[r][c]
            curr = parent[ch]

            if '$' in curr:
                res.append(curr.pop('$'))

            board[r][c] = '#'

            if r > 0 and board[r - 1][c] in curr:
                dfs(r - 1, c, curr)
            if r + 1 < ROWS and board[r + 1][c] in curr:
                dfs(r + 1, c, curr)
            if c > 0 and board[r][c - 1] in curr:
                dfs(r, c - 1, curr)
            if c + 1 < COLS and board[r][c + 1] in curr:
                dfs(r, c + 1, curr)

            board[r][c] = ch

            # Prune empty branches so dead paths are never re-entered
            if not curr:
                del parent[ch]

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] in trie:
                    dfs(r, c, trie)

        return res