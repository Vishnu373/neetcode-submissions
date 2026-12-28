# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        1. Finding the middle
        - Approach slow and fast pointer.
        while fast and fast.next is null:
            slow = slow.next
            fast = fast.next.next
        - Once the loop finishes, slow points at the middle of the list.

        2. Reverse the second half.
        second = slow.next (point towards the first element of second half)
        slow.next = None (makes the 1st half towards None now, no connection with second half)
        prev = None (standalone variable)

        Swap until second reaches null.
        - use temp and prev variables.
        - temp = second.next (before breaking save the node)
        - second.next = prev
        - prev = second
        - second = temp

        3. Merge the two lists
        - take a node from 1st half.
        - take a node from reversed 2nd half.
        - connect them
        - continue until second is null.
        """

        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        prev = slow.next = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        first = head
        second = prev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        