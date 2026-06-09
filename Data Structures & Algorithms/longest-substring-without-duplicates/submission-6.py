class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        char -> index
        
        max_str_so_far = 
        for every character in the str:
            check if we've already seen the character before
                if so, remove all the characters from the positions before that
            if current substring (from right after the last occurence of current character)
                is longer than max_str_so_far, replace max_str_so_far with it
         i j
        zxyzxyz
        j = 3
        i = 1



        z 3
        x 1
        y 2

        
        """

        c_to_last_pos = dict()

        max_so_far_str = 0

        i = 0

        for j, curr in enumerate(s):
            if curr in c_to_last_pos:
                last_pos = c_to_last_pos.pop(curr)
                if i <= last_pos: 
                    i = last_pos + 1
                
            c_to_last_pos[curr] = j
            curr_sub_str_len = j - i + 1

            if not max_so_far_str or max_so_far_str < curr_sub_str_len:
                max_so_far_str = curr_sub_str_len
            
            print(i, j, c_to_last_pos, max_so_far_str)
        
        return max_so_far_str