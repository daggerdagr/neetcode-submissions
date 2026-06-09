class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        """
        -4,-1,-1,0,1,2
        """

        answers = []
        prev = None
        nums.sort()
        print(nums)
        for i in range(len(nums)):
            if nums[i] == prev:
                continue
            
            j = i+1
            k = len(nums) -1
            prev_j = None
            prev_k = None
            while j < k:
                print(nums[i], nums[j], nums[k])
                if nums[j] + nums[k] + nums[i] < 0:
                    j += 1
                elif nums[j] + nums[k] + nums[i] > 0:
                    k -= 1
                elif nums[i] + nums[j] + nums[k] == 0:
                    print(prev_j, nums[j], prev_k, nums[k])
                    if not (prev_j == nums[j] and prev_k == nums[k]):
                        answers.append([nums[i], nums[j], nums[k]])
                    prev_j = nums[j]
                    prev_k = nums[k]
                    j += 1
                    k -= 1
                    
            prev = nums[i]
        
        return answers