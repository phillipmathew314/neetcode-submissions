class Solution:
    class TrieNode:
        def __init__(self, isWord=False):
            self.data = {}
            self.isWord = isWord

    def exist(self, board: List[List[str]], word: str) -> bool:
        # make trie of the word. at each spot in board, check the top level trie. if it matches, then backtrack all locations with that trie. if there's a match, move the trie forward and go to the new position. is it worth keep track of a "seen"? YES
        trie_root = self.TrieNode()
        cur = trie_root
        for char in word:
            cur.data[char] = self.TrieNode()
            cur = cur.data[char]
        cur.isWord = True

        def backtrack(row, col, trie, path):
            if trie.isWord:
                return True
            if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or (row, col) in path:
                return False

            char = board[row][col]
            res = False
            if board[row][col] in trie.data:
                path.add((row, col))
                res |= backtrack(row-1, col, trie.data[char], path)
                res |= backtrack(row+1, col, trie.data[char], path)
                res |= backtrack(row, col+1, trie.data[char], path)
                res |= backtrack(row, col-1, trie.data[char], path)
                path.remove((row, col))
            
            return res

        path = set()
        res = False
        for r in range(len(board)):
            for c in range(len(board[0])):
                res |= backtrack(r, c, trie_root, path)
                if res == True:
                    return True
        
        return False

