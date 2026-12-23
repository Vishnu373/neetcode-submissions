# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        Use floyd tortoise and hare algorithm.
        - Two pointers (slow and fast).
        - slow pointer shifts by 1.
        - fast pointer shifts by 2.
        - If they meet, it's a cycle.

        Initially both start at head.
        Iterate through the linked list with fast pointer until it doesn't reached null.
        - increment slow (slow = slow.next)
        - increment fast (fast = fast.next.next)

        - If slow and fast meet each other:
            - it's a cycle, return True

        Else, exits the loop and return False
        """

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False
        