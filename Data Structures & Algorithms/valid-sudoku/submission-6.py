class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r=defaultdict(set)
        c=defaultdict(set)
        b=defaultdict(set)
        for i in range(9):
            for j in range(9):
                v=board[i][j]
                if v==".":
                    continue
                if v in r[i] or v in c[j] or v in b[i//3,j//3]:
                    return False
                r[i].add(v)
                c[j].add(v)
                b[i//3,j//3].add(v)
        return True

