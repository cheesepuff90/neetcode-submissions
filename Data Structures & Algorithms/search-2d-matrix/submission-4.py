class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1

        while top <= bottom:
            mid = (top + bottom) // 2

            if matrix[mid][-1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                bottom = mid - 1
            else:
                break

        if top > bottom:
            return False
        
        searchRow = (top + bottom) // 2

        i, j = 0, len(matrix[0]) - 1

        while i <= j:
            mid = (i + j) // 2

            curNum = matrix[searchRow][mid]

            if curNum == target:
                return True
            elif curNum > target:
                j -= 1
            else:
                i += 1
        
        return False