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
            idx_middle_matrix = int(len(matrix)/2)
            middle_matrix = matrix[idx_middle_matrix]
            return middle_matrix, idx_middle_matrix

        def recursion_which_num(middle_matrix, idx_middle):
            if target in range(middle_matrix[0], middle_matrix[idx_middle]) and middle_matrix[0] != middle_matrix[idx_middle]:
                middle_matrix = middle_matrix[:idx_middle]
                return middle_matrix

        def recursion_which_num_in_action(middle_matrix, idx_middle):
            try:
                while middle_matrix[0] != middle_matrix[idx_middle]: middle_matrix = recursion_which_num(middle_matrix, idx_middle)
            except IndexError:
                if middle_matrix[0] == target: return True

        middle_matrix, idx_middle_matrix = divide_matrix_in_two(matrix)
        middle_matrix = matrix[idx_middle_matrix]

        idx_first_quarter = int(idx_middle_matrix/2)
        idx_last_quarter = idx_middle_matrix + int(idx_middle_matrix/2)

        if target in range(middle_matrix[0], middle_matrix[-1]): # works
            idx_middle = int(len(middle_matrix)/2)-1
            return recursion_which_num_in_action(middle_matrix, idx_middle)

        # elif target in matrix[:idx_first_quarter]:
        #     print("a")
        #     for m in matrix:
        #         if target in m:
        #             print(m)
        #             idx_middle = int(len(middle_matrix)/2)-1
        #             return recursion_which_num_in_action(middle_matrix, idx_middle)

        # elif target in matrix[idx_first_quarter:idx_middle_matrix]:
        #     print("b")
        #     for m in matrix:
        #         if target in m:
        #             print(m)
        #             idx_middle = int(len(middle_matrix)/2)-1
        #             return recursion_which_num_in_action(middle_matrix, idx_middle)

        # elif target in matrix[idx_middle_matrix:idx_last_quarter]:
        #     print("c")
        #     for m in matrix:
        #         if target in m:
        #             print(m)
        #             idx_middle = int(len(middle_matrix)/2)-1
        #             return recursion_which_num_in_action(middle_matrix, idx_middle)

        # elif target in matrix[idx_last_quarter:]:
        #     print("d")
        #     for m in matrix:
        #         if target in m:
        #             print(m)
        #             idx_middle = int(len(middle_matrix)/2)-1
        #             return recursion_which_num_in_action(middle_matrix, idx_middle)
        # else: return False



matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40],[41,42,43,44], [45,46,47,48], [49,50,51,52], [53,54,55,56], [57,58,5960]]
print(Solution_bis().searchMatrix(matrix = matrix, target = 10))

# print(2 in matrix [:1])
