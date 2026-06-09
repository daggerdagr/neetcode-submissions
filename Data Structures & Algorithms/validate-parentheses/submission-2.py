class Solution:
    def isValid(self, s: str) -> bool:
        """
        for ch in s:
            if "(",
                add to queue
            if ")"
                pop queue -- if not corresponding open, return false

        
        """

        queue = []

        closer_to_opener = {
            "]": "[",
            "}": "{",
            ")": "("
        }
        opener = set(closer_to_opener.values())

        for ch in s:
            if ch in opener:
                queue.append(ch)
            elif ch in closer_to_opener:
                if len(queue) == 0:
                    return False
                last = queue.pop()
                if last != closer_to_opener[ch]:
                    return False
            else:
                return False
        
        return len(queue) == 0