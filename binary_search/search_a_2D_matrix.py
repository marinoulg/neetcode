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

class Solution_bis:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        def divide_matrix_in_two(matrix):
            middle_matrix = matrix[int(len(matrix)/2)]
            return middle_matrix[0], middle_matrix[-1], middle_matrix

        # smallest, biggest, middle_matrix = divide_matrix_in_two(matrix)
        # print("middle matrix:", middle_matrix)
        # smallest, biggest, mid = divide_matrix_in_two(middle_matrix)
        # print(smallest, biggest)
        # while smallest != biggest:

        #     if target in range(smallest, mid):
        #         print(True)
        #         print(middle_matrix)
        #         print(smallest, biggest)

        #     elif target in range(mid, biggest):
        #         print(True)
        #     smallest, biggest, mid = divide_matrix_in_two(middle_matrix)

        smallest, biggest, middle_matrix = divide_matrix_in_two(matrix)
        if target in range(smallest, biggest):
            idx_middle = int(len(middle_matrix)/2)-1
            
            if target in range(middle_matrix[0], middle_matrix[idx_middle]) \
                and middle_matrix[0] != middle_matrix[idx_middle]:

                middle_matrix = middle_matrix[:idx_middle]
                print(middle_matrix)

                idx_middle = int(len(middle_matrix[:mid])/2)-1
                mid = middle_matrix[idx_middle]
                print("mid", mid)
                if target in range(middle_matrix[0], mid) and middle_matrix[0] != mid:
                    print(middle_matrix[0], mid)


print(Solution_bis().searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10))
