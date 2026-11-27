class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if matrix == [[]] or matrix[0] == []:
            return False

        top, bot = 0, len(matrix) - 1
        while top < bot:
            mid = (top+bot)//2
            
            
            if matrix[mid][-1] < target:
                top = mid + 1
            else:
                bot = mid

        row = matrix[top]
        if target > row[-1]:
            return False

        l, r = 0, len(row)-1

        while l < r:
            mid = (l+r)//2

            if row[mid] > target:
                r = mid - 1
            elif row[mid] < target:
                l = mid + 1
            else:
                return True

        return row[l] == target
