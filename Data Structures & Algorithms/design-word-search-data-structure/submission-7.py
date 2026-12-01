class TrieNode: 
    def __init__(self): 
        self.trie = {}
        self.end_of_word = False 

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word: 
            if c not in cur.trie: 
                cur.trie[c] = TrieNode()
            cur = cur.trie[c]
        cur.end_of_word = True
        return 

    def search(self, word: str) -> bool:
        def dfs(j, root): 
            cur = root
            for i in range(j, len(word)): 
                c = word[i]

                if c == ".": 
                    for char in cur.trie.values(): 
                        if dfs(i + 1, char): 
                            return True
                    return False
                else: 
                    if c not in cur.trie: 
                        return False
                    cur = cur.trie[c]

            return cur.end_of_word
            

        return dfs(0, self.root)

            
            

        
