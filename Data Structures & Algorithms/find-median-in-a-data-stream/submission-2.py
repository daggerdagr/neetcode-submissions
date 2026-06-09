import heapq

class MedianFinder:

    """
    1, 7, -3, 4 

    add 1
    [1]
    = 1

    add 7
    [1, 7]
    = (1+7) / 2 = 4

    add -3
    [-3, 1, 7]
    = 1

    add 4
    [-3, 1, 4, 7]
    """

    def __init__(self):
        self.half_1st = []
        self.half_2nd = []
        self.length = 0
        

    def addNum(self, num: int) -> None:
        """
        split to 2 halves, repped as heaps
            1st = max_heap
            2nd = min_heap

        put NUM into first heap
        pop from 1st heap and add to second heap

        if NUM is smaller than 2nd half's smallest number, put into first half
        [-4, 1, 2] [100]
        => [-4, 1] [2, 100]

        [-1] [1, 2, 3]
        

        """
        

        if not self.half_2nd or (self.half_2nd and num < self.half_2nd[0]):
            heapq.heappush_max(self.half_1st, num)
            while len(self.half_1st) > len(self.half_2nd):
                move_num = heapq.heappop_max(self.half_1st)
                heapq.heappush(self.half_2nd, move_num)
        else:
            heapq.heappush(self.half_2nd, num)
            while len(self.half_1st) < len(self.half_2nd) - 1:
                move_num = heapq.heappop(self.half_2nd)
                heapq.heappush_max(self.half_1st, move_num)

        self.length += 1
        

    def findMedian(self) -> float:
        
        
        if self.length % 2 == 0:
            return (self.half_1st[0] + self.half_2nd[0]) / 2
        else:
            return self.half_2nd[0]
        