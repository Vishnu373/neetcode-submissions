# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        Create a dummy node
        set dummy as the tail

        Iterate through both lists if not empty:
        # l1's element is smaller
        - if l1.val < l2.val:
            - tail.next = l1
            - l1 = l1.next

        # l2's element is smaller
        - else:
            - tail.next = l2
            - l2 = l2.next

        - tail = tail.next

        Both lists are of different size
        - l1 has more elements than l2.
        if l1:
            tail.next = l1

        # vice versa
        else:
            tail.next = l2

        return dummy.next # the new head of the list
        """

        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            
            else:
                tail.next = list2
                list2 = list2.next

            tail = tail.next

        
        if list1:
            tail.next = list1

        elif list2:
            tail.next = list2

        
        return dummy.next
        