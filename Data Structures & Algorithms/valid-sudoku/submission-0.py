class Solution:

    def horizontalCheck(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = {}
            for val in row:
                if val.isdigit():
                    if val in seen:
                        return False
                    seen[val] = 1
        return True

    def verticalCheck(self, board: List[List[str]]) -> bool:
        for col in range(9):  # Sudoku is always 9x9
            seen = {}
            for row in range(9):
                val = board[row][col]
                if val.isdigit():
                    if val in seen:
                        return False
                    seen[val] = 1
        return True

    def boxCheck(self, board: List[List[str]]) -> bool:
        for box_row in range(0, 9, 3):  # 3x3 boxes, step by 3
            for box_col in range(0, 9, 3):
                seen = {}
                for i in range(3):
                    for j in range(3):
                        val = board[box_row + i][box_col + j]
                        if val.isdigit():
                            if val in seen:
                                return False
                            seen[val] = 1
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return (
            self.horizontalCheck(board)
            and self.verticalCheck(board)
            and self.boxCheck(board)
        )
