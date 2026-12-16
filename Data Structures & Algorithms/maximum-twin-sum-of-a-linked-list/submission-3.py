# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow = head
        fast = head
        prev = None

        while fast and fast.next: 
            fast = fast.next.next
            tmp = slow.next
            slow.next = prev
            prev = slow
            slow = tmp
            if slow == fast: 
                break
        
        
        head1 = prev
        head2 = slow
        res = 0

        while head1: 
            res = max(res, head1.val + head2.val)
            head1 = head1.next
            head2 = head2.next
        
        return res


        
        
        



        
        
