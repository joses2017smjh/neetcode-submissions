class Nodetree:
    def __init__(self):
        self.isend = False
        self.child = {}
class PrefixTree:

    def __init__(self):
        self.root = Nodetree()
        

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.child:
                curr.child[c] = Nodetree()
            curr =  curr.child[c]
        curr.isend = True

    def search(self, word: str) -> bool:
        cur = self.root
        for c in word:
            if c not in cur.child:
                return False
            cur = cur.child[c]
        return cur.isend
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for c in prefix:
            if c not in cur.child:
                return False
            cur = cur.child[c]
        return True
        