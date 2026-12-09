# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:


        if not head or not head.next:
            return head

        # Find length and last node
        length = 1
        tail = head

        while tail.next:
            tail = tail.next
            length += 1

        # Remove unnecessary rotations
        k = k % length

        if k == 0:
            return head

        # Find the new last node
        steps = length - k
        curr = head

        for _ in range(steps - 1):
            curr = curr.next

        # Make the list circular
        tail.next = head

        # Set new head
        new_head = curr.next

        # Break the circle
        curr.next = None

        return new_head

        
        