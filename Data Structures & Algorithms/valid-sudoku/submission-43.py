class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows9 = [set() for i in range(9)]
        cols9 = [set() for i in range (9)]
        board9 = [set() for i in range(9)]

        for x in range(len(board)):
            for y in range(len(board[0])):
                num_sq = (x//3)*3 + (y//3)
                if board[x][y] != '.':
                    if board[x][y] not in rows9[x] and board[x][y] not in cols9[y] and board[x][y] not in board9[num_sq]:
                        rows9[x].add(board[x][y])
                        cols9[y].add(board[x][y])
                        board9[num_sq].add(board[x][y])
                    else:
                        return False
        return True