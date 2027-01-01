class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        orig = image[sr][sc]

        if orig == color: 
            return image

        n, m = len(image), len(image[0])

        q = deque()
        q.append([sr, sc])

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while q: 
            for _ in range(len(q)): 
                row, col = q.popleft()
                image[row][col] = color
                for dr, dc in directions: 
                    r, c = row + dr, col + dc
                    if 0 <= r < n and 0 <= c < m and \
                        image[r][c] == orig: 
                            q.append([r, c])
                            image[r][c] = color
        
        return image