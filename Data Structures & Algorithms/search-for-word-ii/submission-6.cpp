class Solution {
    struct TrieNode {
        TrieNode* children[26] = {};
        string* word = nullptr;
        int count = 0; // number of unfound words in this subtree
    };

    void insert(TrieNode* root, string& w) {
        TrieNode* cur = root;
        for (char c : w) {
            int idx = c - 'a';
            if (!cur->children[idx]) {
                cur->children[idx] = new TrieNode();
            }
            cur = cur->children[idx];
            cur->count++;
        }
        cur->word = &w;
    }

public:
    vector<string> findWords(vector<vector<char>>& board, vector<string>& words) {
        TrieNode root;
        for (string& w : words) {
            insert(&root, w);
        }

        int ROWS = board.size();
        int COLS = board[0].size();
        vector<string> res;

        function<int(int, int, TrieNode*)> dfs = [&](int r, int c, TrieNode* node) -> int {
            char ch = board[r][c];
            int idx = ch - 'a';
            TrieNode* next = node->children[idx];
            if (!next || next->count == 0) return 0;

            int found = 0;
            if (next->word) {
                res.push_back(*next->word);
                next->word = nullptr; // avoid duplicates
                found = 1;
            }

            board[r][c] = '#';

            if (r > 0 && board[r - 1][c] != '#') found += dfs(r - 1, c, next);
            if (r + 1 < ROWS && board[r + 1][c] != '#') found += dfs(r + 1, c, next);
            if (c > 0 && board[r][c - 1] != '#') found += dfs(r, c - 1, next);
            if (c + 1 < COLS && board[r][c + 1] != '#') found += dfs(r, c + 1, next);

            board[r][c] = ch;
            next->count -= found; // prune subtree once all its words are found
            return found;
        };

        for (int r = 0; r < ROWS; r++) {
            for (int c = 0; c < COLS; c++) {
                if (root.children[board[r][c] - 'a']) {
                    dfs(r, c, &root);
                }
            }
        }

        return res;
    }
};