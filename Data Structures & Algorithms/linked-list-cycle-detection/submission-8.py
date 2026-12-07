# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        hash = set()
        it = head
        while it:
            if(it in hash):
                return True
            hash.add(it)
            it = it.next
        return False
            
    
        