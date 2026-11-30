class Solution:
    def search(self, nums: list[int], target: int) -> int:
        if target not in nums:
            return -1
        else:
            for i in range(len(nums)):
                elem = nums[i]
                if elem == target:
                    return i



nums = [-1,0,2,4,6,8]
target = 4
print(Solution().search(nums, target))
