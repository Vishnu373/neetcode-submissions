# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Create a dummy node with value 0 and it's next is head.
        two pointer:-
        left = dummy, right = head (initially)

        # shifting right pointer by n positions
        while n > 0 and right:
            right = right.next
            n -= 1
        
        # shifting left to make it reach at the removing node - 1
        # shifting right to end of the list
        while right:
            left = left.next
            right = right.next

        # removing node
        left.next = left.next.next
        
        # return the head
        return dummy.next
        """

        dummy = ListNode(0, head)
        left, right = dummy, head

        while n > 0 and right:
            right = right.next
            n -= 1

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next
        return dummy.next

        