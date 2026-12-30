class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        dp = [[0] * cols for _ in range(rows)]
        res = 0
        for i in range(rows):  
            for j in range(cols):
                if matrix[i][j] == "0":
                    continue


                left = int(dp[i][j-1]) if j-1 >= 0 < cols else 0
                up = dp[i-1][j] if i - 1 >= 0 else 0
                diag = int(dp[i-1][j-1]) if 0 <= i-1 < rows and 0 <= j-1 < cols else 0

                dp[i][j] = 1 + min(left, up, diag)
                res = max(res, dp[i][j])
   
        return res * res
        

                
