class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        find the minimum

        len = 6
        mid = len/2 = 3
        3, 4, 5, 6, 1, 2
                 m       

        find the min of each half
        r1:
        left:
            3
            (because first elem is smaller than last elem)
        right: # more complex
            because first elem is larger than last elem,
                it's possible that there's a minim within this half
            apply the same logic of "find minim" here
        return the minim of the left and right

        6, 1, 2
           m
        len = 3
        m = 3/2 = 1
        left:
            min = 6 (first elem is equal to last elem)
        right:
            min = 1

        """

        """
        end = mid_i - 1
        end = start - 1
        
        start = mid
        """
        global min_so_far
        min_so_far = nums[0]

        def findMinHelper(start, end):
            global min_so_far

            local_min = None
            if start > end:
                local_min = None
                return
            
            if nums[start] <= nums[end]:
                local_min = nums[start]

                print("local_min:", local_min)
                print("min_so_far:", min_so_far)

                if local_min is not None and local_min < min_so_far:
                    min_so_far = local_min
            else:
                mid_i = (start + end) // 2

                findMinHelper(start, mid_i)
                findMinHelper(mid_i + 1, end)
            return 

        # return findMinHelper(0, len(nums) - 1)

        findMinHelper(0, len(nums) - 1)
        return min_so_far
        """
        2, 1

        start = 0
        end = 1

        m = 1 // 2 = 0
        

        left: [start=0:end=-1] = [2]
        right: [start=1:end=1] = [1]

        sample:
        0, 1, 2, 3, 4
        (start + end) / 2 = (0 + 4) / 2 = 2
        [][]
        0, 1
        (0 + 1) // 2 = 0

        0, 1, 2
        (0 + 2) // 2 = 1

        """

        

        