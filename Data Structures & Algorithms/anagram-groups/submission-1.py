class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        for every str in list:
            create the key corresponding to the group of letters in the string
            store the str into the key entry in the dict
        return all the items in the dict
        """

        dct = defaultdict(lambda: [])

        a_ord = ord('a')

        def create_key(s):
            ch_ct = [0] * 26
            for ch in s:
                ch_ct[ord(ch) - a_ord] += 1
            return tuple(ch_ct)

        for s in strs:
            dct[create_key(s)].append(s)
        
        return list(dct.values())
            