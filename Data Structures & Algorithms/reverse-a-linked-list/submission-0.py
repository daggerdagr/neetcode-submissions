# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        0 1 2 3
        
        head = head
        rest = head.next = 1>2>3

        - give me the rest_head and rest_end nodes of rest
        i'll connect rest_end.next to head
        head.next = None (zero out)
        return head

        1, 2 3
        > rest_head 3, rest_end = 2
        3 2->1
        return rest_head

        2, 3
        rest_head = 3, rest_end = 3
        3->2
        return rest_head

        3
        head = head
        rest = head.next = None
        return rest_head = head, rest_end = head
        """
        if not head:
            return head

        def helper(head):
            rest = head.next
            
            if not rest:
                end = head
            else:
                rest_head, rest_end = helper(rest)
                head.next = None
                rest_end.next = head

                end = head
                head = rest_head
            
            return head, end
        
        return helper(head)[0]