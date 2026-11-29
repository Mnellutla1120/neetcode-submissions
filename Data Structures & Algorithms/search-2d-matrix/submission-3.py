class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
            l = 0
            r = len(matrix) * len(matrix[0]) - 1

            while l <= r:
                 m = (l + r) // 2
                 number_of_columns = len(matrix[0])
                 row = m // number_of_columns
                 col = m % number_of_columns
                 if matrix[row][col] < target:
                     l = m + 1
                 elif matrix[row][col] > target:
                     r = m - 1
                 else:
                     return True
            
            return False

