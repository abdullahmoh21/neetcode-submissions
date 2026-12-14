# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        node1 = l1
        node2 = l2
        head = cur = ListNode()
        carry = 0
        while node1 != None or node2 != None:
            node1_val = node1.val if node1 else 0
            node2_val = node2.val if node2 else 0

            total = node1_val + node2_val + carry
            digit = total % 10
            carry = total //10

            cur.next = cur = ListNode(digit)
            if node1:
                node1 = node1.next
            if node2:
                node2 = node2.next
        
        if carry:
            cur.next = ListNode(carry)
        
        return head.next
