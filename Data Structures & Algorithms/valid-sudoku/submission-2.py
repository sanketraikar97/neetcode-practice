class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def check_duplicates(string)-> bool:
            dp=[]
            for char in string:
                if char in dp:
                    return False
                dp.append(char)
            return True

        rs,re = 0,3
        for row in board:
            cleaned_row = [ch for ch in row if ch != '.']
            row_flag = check_duplicates(cleaned_row)
            if row_flag == False: return False
        
        for col in zip(*board):
            cleaned_col = [ch for ch in col if ch != '.']
            col_flag = check_duplicates(cleaned_col)
            if col_flag == False: return False
        
        for i in range(3):
            for j in range(3):
                start = i*3
                end = j*3
                submatrix = []
                for k in range(3):
                    for l in range(3):
                        submatrix.append(board[start+k][end+l])
                clean_sub = [ch for ch in submatrix if ch != '.']
                sub_flag = check_duplicates(clean_sub)
                if sub_flag == False: return False
        return True