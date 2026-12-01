class Node:
    def __init__(self):
        self.children = [None] * 26
        self.isLeaf = False

class PrefixTree:
    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            curIdx = ord(c) - ord('a')
            if curr.children[curIdx]:
                curr = curr.children[curIdx]
            else:
                curr.children[curIdx] = Node()
                curr = curr.children[curIdx]
        
        curr.isLeaf = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            curIdx = ord(c) - ord('a')

            if not curr.children[curIdx]:
                return False
            
            curr = curr.children[curIdx]
        
        return True if curr.isLeaf else False

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            curIdx = ord(c) - ord('a')

            if not curr.children[curIdx]:
                return False
            
            curr = curr.children[curIdx]

        return True        