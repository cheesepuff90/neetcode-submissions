class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isLeaf = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            if not cur.children[ord(c) - ord('a')]:
                cur.children[ord(c) - ord('a')] = TrieNode()
            
            cur = cur.children[ord(c) - ord('a')]
        
        cur.isLeaf = True

    def search(self, word: str) -> bool:
        def dfs(idx, node):
            if not node:
                return False
            
            if idx == len(word):
                return node.isLeaf

            char = word[idx]

            if char == '.':
                for child in node.children:
                    if child and dfs(idx + 1, child):
                        return True
                return False
            
            else:
                curIdx = ord(char) - ord('a')
                return dfs(idx + 1, node.children[curIdx])
            
        return dfs(0, self.root)
