class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        """
            You should aim for a solution with O(n) time and O(n) space, where n is the size of the input array.
        """
        # Check (max) rectangle
            # by checking each column inidividually against the next one (in both sides)

        # def minis_to_use(heights):
        #     return [elem-1 for elem in heights]

        def try_with_min(min_cons, consecutives):
            # print(min_cons)
            # print("consecutives:", consecutives)

            remainder = []
            cons_copy = []
            if consecutives != []:
                for i in reversed(range(1, len(consecutives))):
                    elem = consecutives[i]
                    next_ = consecutives[i-1]
                    # print(elem, next_)
                    if elem >= min_cons :
                        if next_ >= min_cons:
                            cons_copy.append(min_cons)
                        else:
                            cons_copy.append(min_cons)

                    else:
                        remainder.append(cons_copy)
                        cons_copy = []
                    # print(elem, ":", cons_copy)

                if consecutives[0] >= min_cons :
                    cons_copy.append(min_cons)
                # print(consecutives[0], ":", cons_copy)
                remainder.append(cons_copy)

                # print("consecutives:", consecutives, cons_copy)
                # print()
                # print(remainder)
                biggest = sorted(remainder, reverse=True)[0]
                # print(biggest)

                if biggest != []:
                    max_rectangle = biggest[0]*len(biggest)
                    # print(f"mini: {min_cons} — biggest: {biggest}", end=": ")
                    # print("max_rectangle:",max_rectangle)
                    return max_rectangle
                else: return 0

            else: return 0

        def left_test(heights, res_list):
            # print("LEFT ————————————————————")
            for i in range(len(heights)):
                for elem in sorted(list(set(heights))):
                    left = (heights[:i+i])
                    # print(left)
                    res_list.append(try_with_min(elem, left))
                # print()
            return res_list

        def right_test(heights, res_list):
            # print("RIGHT ————————————————————")
            for i in range(len(heights)):
                for elem in sorted(list(set(heights))):
                    right = (heights[i:])
                    # print(right)
                    res_list.append(try_with_min(elem, right))
                # print()
            return res_list

        def result(heights):
            res_list = []
            res_list = (left_test(heights, res_list))
            res_list = (right_test(heights, res_list))
            return (sorted(list(set(res_list)), reverse=True)[0])

        return result(heights)




# print(Solution().largestRectangleArea(heights = [7,1,7,2,2,4])) # expect 8
# print()
# print(Solution().largestRectangleArea(heights = [1,3,7])) # expect 7 -- True10
# print()
# print(Solution().largestRectangleArea(heights=[2,1,5,6,2,3])) # expect 10 -- True

heights=[4,2,0,3,2,5]
print(Solution().largestRectangleArea(heights))
