# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Iterative approach:
        2 pointers - prev = empty (initially), curr = head (initially)

        Iterate through the linkedlist, until curr is null,
        - store curr.next in temporary variable (so you have reference to next node)
        - set curr.next to prev
        - shift prev to curr
        - set curr.next to null

        return prev (the new head)
        """
        prev, curr = None, head

        while curr:
            nxt = curr.next # temporary variable
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

        