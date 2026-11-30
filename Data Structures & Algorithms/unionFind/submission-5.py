class UnionFind:
    
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n
        self.size = n
    

    def find(self, x: int) -> int:
        if x != self.parent[x]: 
            self.parent[x] = self.find(self.parent[x])
        
        return self.parent[x]
        
        
    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)
        
            
    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px != py: 
            if self.rank[px] < self.rank[py]: 
                self.parent[px] = py
                self.rank[py] += self.rank[px]
            else: 
                self.parent[py] = px
                self.rank[px] += self.rank[py]
            self.size -= 1
            return True
        return False
        

    def getNumComponents(self) -> int:
        return self.size
        