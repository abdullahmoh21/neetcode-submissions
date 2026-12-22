class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        clear_first_r = any(val == 0 for val in matrix[0])
        clear_first_c = any(row[0] == 0 for row in matrix)

        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0
        
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        
        if clear_first_r:
            matrix[0] = [0] * len(matrix[0])
        if clear_first_c:
            for i in range(len(matrix)):
                matrix[i][0] = 0
        
    
