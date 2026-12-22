class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for r in range(9):
            rowset = set()
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in rowset:
                    return False
                else:
                    rowset.add(board[r][c])
        
        for c in range(9):
            colset = set()
            for r in range(9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in colset:
                    return False
                else:
                    colset.add(board[r][c])
        
        
        for start_r in range(0, 9, 3):
            for start_c in range(0, 9, 3):
                boxset = set()
                for r in range(start_r, start_r + 3):
                    for c in range(start_c, start_c + 3):
                        if board[r][c] == ".":
                            continue
                        if board[r][c] in boxset:
                            return False
                        else:
                            boxset.add(board[r][c])
        
        return True
