class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = str()
        for elem in matrix: m += "".join(str(elem)).replace("[", "").replace("]", "").replace(",", "")+ " "
        if str(target) in (m.split()): return True
        else: return False

class Solution_bis:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        for elem in matrix:
            if elem[-1] >= target:
                for poss in elem:
                    if poss == target: return True
            elif elem[-1] < target: next
        return False




print(Solution_bis().searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10))
