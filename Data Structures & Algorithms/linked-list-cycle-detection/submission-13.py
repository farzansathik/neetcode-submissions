# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        cycle_set = set()
        a = head

        while a not in cycle_set:
            if a == None:
                return False
            cycle_set.add(a)
            a = a.next
        return True


