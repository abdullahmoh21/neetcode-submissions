class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        pacific, atlantic = set(), set()

        for r in range(len(heights)):
            for c in range(len(heights[0])):
                if r == 0 or c == 0:
                    pacific.add((r,c))
                if r == rows - 1 or c == cols - 1:
                    atlantic.add((r, c))

        def bfs(visited):
            q = deque(visited)
            while q:
                r, c = q.popleft()
                for dr, dc in [(1,0),(-1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in visited:
                        continue

                    if heights[r][c] <= heights[nr][nc]:
                        visited.add((nr, nc))
                        q.append((nr, nc))

            return visited
        
        return list(bfs(pacific) & bfs(atlantic))
                    

    
        

            