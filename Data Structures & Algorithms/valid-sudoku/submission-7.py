class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row checks
        for curr_row in board:
            filtered = [c for c in curr_row if c != '.']
            if len(filtered) != len(set(filtered)):
                return False

        # col checks
        for col in zip(*board):
            filtered = [c for c in col if c != '.']
            if len(filtered) != len(set(filtered)):
                return False

        # sub-box checks
        for box_i in (0, 3, 6):
            for box_j in (0, 3, 6):
                if not self.sub_box_validator(board, box_i, box_i + 3, box_j, box_j + 3):
                    return False

        return True

    def sub_box_validator(self, board, range_i, range_ii, range_ji, range_jj):
        sub_box_set = set()
        for i in range(range_i, range_ii):
            for j in range(range_ji, range_jj):
                curr_cell = board[i][j]
                if curr_cell == '.':
                    continue
                if curr_cell not in sub_box_set:
                    sub_box_set.add(curr_cell)
                else:
                    return False
        return True