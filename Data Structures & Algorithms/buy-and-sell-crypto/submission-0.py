class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """

        [10,1,5,6,7,1]
                L   R
        diff = 6

        thoughts:
        - find the combo where the R is max and the L is min
        
        possible:
        - while i_L and i_R != len:
            - if i_L >= i_R, move R >>
            - if L elem is larger than L elem, move L >>
                - else
                    store the difference if > 0 and > previous tracked difference
                    move R >>
        """

        iL = 0
        iR = 0

        so_far = 0
        while iR < len(prices):
            if iL >= iR:
                iR += 1
            elif prices[iL] > prices[iR]:
                iL += 1
            else:
                so_far = max(so_far, prices[iR] - prices[iL])
                iR += 1
        
        return so_far
            