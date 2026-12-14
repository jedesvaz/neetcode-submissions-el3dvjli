class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenRow = {}
        seenColumn = {}
        seenBox = {}

        for r in range(len(board)):
            seenRow[r] = set()
            for c in range(len(board)):
                
                seenColumn[c] = set()
                seenBox[(r//3, c // 3)] = set()
        for i in range(len(board)):
            for j in range(len(board)):
                if ((board[i][j] in seenRow[i] 
                    or board[i][j] in seenColumn[j] 
                    or board[i][j] in seenBox[i//3, j // 3]) 
                    and board[i][j] != '.') :
                    return False
                seenRow[i].add(board[i][j])
                seenColumn[j].add(board[i][j])
                seenBox[i//3, j // 3].add(board[i][j])
        return True
            