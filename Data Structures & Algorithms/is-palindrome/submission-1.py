class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        s = s.lower()

        while i <= j:
            if s[i] == ' ' or not s[i].isalnum():
                i += 1
                continue
            if s[j] == ' ' or not s[j].isalnum():
                j -= 1
                continue
            if s[i] != s[j]:
                print(i, j)
                return False
            else:
                i += 1
                j -= 1
        
        return True