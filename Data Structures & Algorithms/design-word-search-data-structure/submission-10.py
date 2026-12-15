class TrieNode: 
    def __init__(self): 
        self.children = {}
        self.eof = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root
        for s in word: 
            if s not in cur.children: 
                cur.children[s] = TrieNode()
            cur = cur.children[s]
        cur.eof = True

    def search(self, word: str) -> bool:
        def _s(j, root): 
            cur = root
            for i in range(j, len(word)): 
                c = word[i]
                if c == '.': 
                    for child in cur.children.values(): 
                        if _s(i + 1, child): 
                            return True
                    return False
                else: 
                    if c not in cur.children: 
                        return False
                    cur = cur.children[c]
            return cur.eof

        return _s(0, self.root)