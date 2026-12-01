class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ro=defaultdict(set)
        co=defaultdict(set)
        bo=defaultdict(set)
        for i in range(9):
            for j in range(9):
                val=board[i][j]
                if val==".":
                    continue
                if (val in ro[i] or val in co[j] or val in bo[(i//3,j//3)]):
                    return False
                ro[i].add(val)
                co[j].add(val)
                bo[i//3,j//3].add(val)
        return True