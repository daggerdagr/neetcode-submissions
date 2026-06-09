class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        """
        find the ct of all nums

        then find the top K of the cts by:
            for each ct:
                if ct is larger than top, list.push to the front of ranking
                if ranking is > k, pop the smallest item in the back
        """

        cts = defaultdict(lambda: 0)
        max_ct = -1
        for n in nums:
            cts[n] += 1
            if cts[n] > max_ct:
                max_ct = cts[n]

        print(cts)
        print(max_ct)
        
        bucketing = [[] for i in range(max_ct + 1)]

        for num, ct in cts.items():
            bucketing[ct].append(num)

        print(bucketing)

        ranking = []
        for i in range(max_ct, -1, -1):
            for num in bucketing[i]:
                ranking.append(num)
                if len(ranking) >= k:
                    return ranking
            
            

        # return [num for num, ct in ranking]




