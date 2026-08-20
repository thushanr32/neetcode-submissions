from collections import Counter
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(0,9):
            row = board[i]
            if self.hasDuplicates(row):
                return False
            for j in range(0,9):
                column = [row[j] for row in board]
                if self.hasDuplicates(column):
                    return False

        sub_box = [board[i][j] for i in range(0,3) for j in range(0,3)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(3,6) for j in range(0,3)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(6,9) for j in range(0,3)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(0,3) for j in range(3,6)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(3,6) for j in range(3,6)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(6,9) for j in range(3,6)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(0,3) for j in range(6,9)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(3,6) for j in range(6,9)]
        if self.hasDuplicates(sub_box):
            return False

        sub_box = [board[i][j] for i in range(6,9) for j in range(6,9)]
        if self.hasDuplicates(sub_box):
            return False

        return True

    def hasDuplicates(self, lst_board: List[List[str]]) -> bool:
        filtered = [x for x in lst_board if x != "."]
        return len(filtered) != len(set(filtered))
        
    

                
                
                
       