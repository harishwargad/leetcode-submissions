# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        a = list1
        b = list2

        if a == None:
            return b
        elif b == None:
            return a
        elif a.val <= b.val:
            a.next = self.mergeTwoLists(a.next, b)
            return a
        else:
            b.next = self.mergeTwoLists(b.next, a)
            return b


