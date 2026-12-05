# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #first = slow

        current = slow.next
        it = slow.next = None
        while current:
            temp = current.next
            current.next =  it
            it = current
            current = temp

        first, secon = head, it
        while secon:
            temp1, temp2 = first.next, secon.next
            first.next = secon
            secon.next = temp1
            first, secon = temp1, temp2
            
            

        