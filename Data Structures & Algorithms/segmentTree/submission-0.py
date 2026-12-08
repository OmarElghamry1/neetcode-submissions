class Node: 
    def __init__(self, L, R, total): 
        self.sum = total
        self.left = None
        self.right = None
        self.L = L
        self.R = R

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self.build(0,len(nums) - 1, nums)
    
    def build(self, L, R, nums): 
        if L == R: 
            return Node(L, R, nums[L])
        
        root = Node(L, R, 0)
        M = (L + R) // 2
        root.left = self.build(L, M, nums)
        root.right = self.build(M + 1, R, nums)
        root.sum = root.left.sum + root.right.sum
        return root

    
    def update(self, index: int, val: int) -> None:
        self.recursive_update(self.root, index, val)
        
    def recursive_update(self, root, index, val): 
        if root.L == root.R: 
            root.sum = val
            return 

        M = (root.L + root.R) // 2

        if index > M: 
            self.recursive_update(root.right, index, val)
        else: 
            self.recursive_update(root.left, index, val)

        root.sum = root.left.sum + root.right.sum
        

    def query(self, L: int, R: int) -> int:
        return self.recursive_query(self.root, L, R)

    def recursive_query(self, root, L, R): 
        if L == root.L and R == root.R: 
            return root.sum
        
        M = (root.L + root.R) // 2
        if L > M: 
            return self.recursive_query(root.right, L, R)
        elif R <= M: 
            return self.recursive_query(root.left, L, R)
        else: 
            return self.recursive_query(root.left, L, M) + \
                    self.recursive_query(root.right, M + 1, R)


