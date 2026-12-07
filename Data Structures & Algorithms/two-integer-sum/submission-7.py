class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        potential_solutions = {}
        for ind, num in enumerate(nums):
            if target - num in potential_solutions:
                return [potential_solutions[target - num], ind]
            potential_solutions[num] = ind