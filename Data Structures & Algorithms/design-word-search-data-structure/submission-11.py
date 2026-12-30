class TrieNode: 
    def __init__(self): 
        self.childs = {}
        self.eof = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word: 
            if c not in cur.childs: 
                cur.childs[c] = TrieNode()
            cur = cur.childs[c]
        cur.eof = True

    def search(self, word: str) -> bool:
        def s(j, root): 
            cur = root
            for i in range(j, len(word)): 
                c = word[i]
                if c == '.': 
                    for child in cur.childs.values(): 
                        if s(i + 1, child): 
                            return True
                    return False

                else: 
                    if c not in cur.childs: 
                        return False
                    cur = cur.childs[c]
            return cur.eof
        
        return s(0, self.root)


