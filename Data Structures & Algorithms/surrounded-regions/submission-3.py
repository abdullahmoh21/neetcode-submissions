class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        safe = set()
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O" and (r == 0 or r == rows - 1 or c == 0 or c == cols - 1):
                    safe.add((r, c))
        
        q = deque(safe)
        while q:
            r, c = q.popleft()

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in safe:
                    continue
                
                if board[nr][nc] != "O":
                    continue

                q.append((nr, nc))
                safe.add((nr, nc))
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O" and (r, c) not in safe:
                    board[r][c] = "X"
