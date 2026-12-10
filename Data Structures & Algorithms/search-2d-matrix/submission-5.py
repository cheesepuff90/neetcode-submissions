class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        first_row, last_row = 0, len(matrix) - 1
        target_row = -1

        while first_row <= last_row:
            mid_row = (first_row + last_row) // 2

            if target < matrix[mid_row][0]:
                last_row = mid_row - 1
                continue
            elif target > matrix[mid_row][-1]:
                first_row = mid_row + 1
                continue
            target_row = mid_row
            break
            
        if target_row == -1:
            return False
        
        first_col, last_col = 0, len(matrix[0]) - 1

        while first_col <= last_col:
            mid_col = (first_col + last_col) // 2

            if matrix[target_row][mid_col] < target:
                first_col = mid_col + 1
                continue
            elif matrix[target_row][mid_col] > target:
                last_col = mid_col - 1
                continue
            else:
                return True

        return False
