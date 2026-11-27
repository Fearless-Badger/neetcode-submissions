class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROW  = len(matrix)    # m
        COLS = len(matrix[0]) # n

        # binary search last column

        # l = top, r = bot
        bot, top = len(matrix)-1, 0
        while bot > top:
            mid = (bot+top)//2
            if matrix[mid][-1] < target:
                top = mid + 1
            else: # matrix[mid][-1] >= target:
                bot = mid

        row = matrix[bot]

        # binary search in row
        l, r = 0, COLS-1
        while l < r:
            mid = (l+r)//2
            if row[mid] < target:
                l = mid + 1
            else:
                r = mid
        
        return row[l] == target
        