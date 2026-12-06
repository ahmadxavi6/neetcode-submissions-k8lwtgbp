class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i,n in enumerate(nums):
            complemnt = target - n
            if complemnt in seen:
                return [seen[complemnt],i]
            seen[n] = i
        return []

        