class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        original, not-yet-optimized

        def helper(nums, target, so_far = [])
            if target == 0, add a copy of the currently running SO_FAR list to the results list, return
            else if target < 0 (negative):
                return

            for each number CURR in nums:
                call combinationSum(nums, target - CURR)
        ---
        possible ideas for optimization - sort the nums list, skip the rest if they're already are too big
        """

        # original
        results = []

        def helper(nums, target, so_far):
            if target == 0:
                results.append(so_far[:])
                return
            elif target < 0:
                return
            
            for i, num in enumerate(nums):
                so_far.append(num)
                helper(nums[i:], target - num, so_far)
                so_far.pop()
        
        helper(nums, target, [])

        return results

