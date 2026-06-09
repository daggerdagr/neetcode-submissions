class TreeNode:
    def __init__(self, ch):
        self.ch = ch
        self.next_letters = dict() # 'letter' to the node representing
        self.end_marker = False

    def get_next_letter_if_exist(self, ch):
        if ch in self.next_letters:
            return self.next_letters[ch]
        else:
            return None

    def get_or_create_next_letter(self, ch):
            curr = self.get_next_letter_if_exist(ch)
            if not curr:
                curr = TreeNode(ch)
                self.next_letters[ch] = curr # add to child - can be abstracted out
            
            return curr
        
    def add_end_marker(self):
        self.end_marker = True

class PrefixTree:

    def __init__(self):
        """
        "dog" => d -> o -> g -> NONE as endmarker
        "do" => d -> o -> [g, NONE as endmarker]
        "cat" => c -> a -> t -> NONE as endmarker

        start_node = [d, c]

        startsWith would try to see if there's an endmarker in the final letter's node
        """
        
        self.start_node = TreeNode(None)
        

    def insert(self, word: str) -> None:
        curr = self.start_node
        for c in word:
            curr = curr.get_or_create_next_letter(c)
        curr.add_end_marker()

    def search(self, word: str) -> bool:
        curr = self.start_node
        for c in word:
            curr = curr.get_next_letter_if_exist(c)
            if not curr:
                return False
        return curr.end_marker

    def startsWith(self, prefix: str) -> bool:
        curr = self.start_node
        for c in prefix:
            curr = curr.get_next_letter_if_exist(c)
            if not curr:
                return False
        return True
        
        