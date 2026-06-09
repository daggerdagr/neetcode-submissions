# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        """
        while we havent gone through both list:
            whichever is smaller between the heads of the two list:
                set as next
                move that list's head to its next

            connect current node to next

            set current node to next
        
        whichever list we haven't finished, connect it to the rest of the new list
        """

        buffer_head = ListNode(val=-1)
        curr = buffer_head

        while list1 and list2:
            if list1.val < list2.val:
                next_node = list1
                list1 = list1.next
            else:
                next_node = list2
                list2 = list2.next
            
            curr.next = next_node
            curr = next_node
        
        if list1:
            curr.next = list1
        elif list2:
            curr.next = list2
        
        return buffer_head.next
