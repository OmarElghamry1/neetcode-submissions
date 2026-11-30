class TrieNode: 
    def __init__(self): 
        self.trie = {}
        self.word = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        cur = self.root
        for w in word: 
            if w not in cur.trie: 
                cur.trie[w] = TrieNode()
            cur = cur.trie[w]
        cur.word = True
        return     

    def search(self, word: str) -> bool:
        cur = self.root
        for w in word: 
            if w not in cur.trie: 
                return False
            cur = cur.trie[w]
        return cur.word

        
    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for w in prefix: 
            if w not in cur.trie: 
                return False
            cur = cur.trie[w]
        return True

        
        
        