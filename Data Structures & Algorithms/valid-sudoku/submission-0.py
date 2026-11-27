class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        sqrs = defaultdict(set)

        for rowN in range(0, 9, 1):
            for colN in range(0, 9, 1):
                if board[rowN][colN] == '.':
                    continue
                if (board[rowN][colN] in rows[rowN]
                 or board[rowN][colN] in cols[colN]
                 or board[rowN][colN] in sqrs[(rowN//3,colN//3)]):
                    return False



                cols[colN].add(board[rowN][colN])
                rows[rowN].add(board[rowN][colN])
                sqrs[(rowN//3,colN//3)].add(board[rowN][colN])

        return True