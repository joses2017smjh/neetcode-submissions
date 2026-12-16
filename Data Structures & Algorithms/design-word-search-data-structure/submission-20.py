class TreeNode:
    def __init__(self):
        self.option = {}
        self.endofw = False

class WordDictionary:

    def __init__(self):
        self.root = TreeNode()
        
    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch in curr.option:
                curr = curr.option[ch]
                continue
            else:
                curr.option[ch] = TreeNode()
            curr = curr.option[ch]
        #curr.option[ch] = True
        curr.endofw = True
        
    def search(self, word: str) -> bool:
        curr = self.root
        def dfsrec(root, index):
            for i in range(index, len(word)):
                c = word[i]
                if c == '.':
                    for c in root.option.values():
                        if dfsrec(c, i+ 1):
                            return True
                    return False
                else:
                    if c not in root.option:
                        return False
                    root = root.option[c]
            return root.endofw
        return dfsrec(curr, 0)