class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_vals = defaultdict(list)
        col_vals = defaultdict(list)
        grid_vals = defaultdict(list)


        for r in range(9):
            for c in range(9):
                val = board[r][c]
                
                if val == ".":
                    continue
                
                if (val in row_vals[r] or 
                    val in col_vals[c] or 
                    val in grid_vals[ ( r // 3, c // 3 ) ]
                ):
                    return False
                row_vals[r].append(val)
                col_vals[c].append(val)
                grid_vals[ ( r // 3 , c // 3 ) ].append(val)

        return True