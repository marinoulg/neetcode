class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = str()
        for elem in matrix: m += "".join(str(elem)).replace("[", "").replace("]", "").replace(",", "")+ " "
        if str(target) in (m.split()): return True
        else: return False



print(Solution().searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10))
# matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]]
# target = 10
