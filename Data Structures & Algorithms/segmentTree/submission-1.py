class Node: 
    def __init__(self, start, end): 
        self.sum = 0
        self.left = None
        self.right = None
        self.start = start
        self.end = end

class SegmentTree:    
    def __init__(self, nums: List[int]):
        self.root = self.build(0, len(nums) - 1, nums)

    def build(self, L, R, nums): 
        if L == R: 
            node = Node(L, R)
            node.sum = nums[R]
            return node

        root = Node(L, R)        
        M  = (L + R) // 2
        root.left = self.build(L, M, nums)
        root.right = self.build(M + 1, R, nums)
        root.sum = root.left.sum + root.right.sum 
        return root

        
    def update(self, index: int, val: int) -> None:
        self._update_recursive(self.root, index, val)
                

    def query(self, L: int, R: int) -> int:
        return self._query_recursive(self.root, L, R)

    
    def _query_recursive(self, root, L, R): 
        if root.start == L and root.end == R: 
            return root.sum

        M = (root.start + root.end) // 2

        if R <= M: 
            return self._query_recursive(root.left, L, R)

        elif L > M: 
            return self._query_recursive(root.right, L, R)
        
        else: 
            return self._query_recursive(root, L, M) + \
                self._query_recursive(root, M + 1, R)
            
    
    def _update_recursive(self, root, index, val): 
        if root.start == root.end: 
            root.sum = val
            return 
        M = (root.start + root.end) // 2
        if index <= M: 
            self._update_recursive(root.left, index, val)
        elif index > M: 
            self._update_recursive(root.right, index, val)
            
        root.sum = root.left.sum + root.right.sum

    
        


