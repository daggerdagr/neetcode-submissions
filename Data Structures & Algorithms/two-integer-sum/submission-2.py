class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        elem_to_i = dict()
        for i, num in enumerate(nums):
            elem_to_i[num] = i
        for i, num in enumerate(nums):
            diff = target - num
            if diff in elem_to_i:
                if i == elem_to_i[diff]:
                    continue
                return [i, elem_to_i[diff]] if i < elem_to_i[diff] else [elem_to_i[diff], i]
        