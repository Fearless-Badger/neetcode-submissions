class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        sqrs = defaultdict(set)

        n = len(board[0])

        for rowN in range(n):
            for colN in range(n):
                if board[rowN][colN] == '.':
                    continue

                if (board[rowN][colN] in rows[rowN] or
                    board[rowN][colN] in cols[colN] or 
                    board[rowN][colN] in sqrs[(rowN//3, colN//3)]):
                    return False
                
                rows[rowN].add(board[rowN][colN])
                cols[colN].add(board[rowN][colN])
                sqrs[(rowN//3, colN//3)].add(board[rowN][colN])

        return True