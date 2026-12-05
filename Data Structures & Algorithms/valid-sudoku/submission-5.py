class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [[set() for _ in range(3)] for _ in range(3)]

        for r in range(9):
            for c in range(9):
                ch = board[r][c]

                if ch == '.': continue
                if ch in rows[r]: return False
                if ch in cols[c]: return False
                if ch in boxes[r//3][c//3]: return False

                rows[r].add(ch)
                cols[c].add(ch)
                boxes[r//3][c//3].add(ch)
        return True