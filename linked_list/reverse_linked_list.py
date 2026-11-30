# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: [ListNode]) -> [ListNode]:
        new = []
        for elem in head[::-1]:
            new.append(elem)
        return new

head = [0,1,2,3]
print(Solution().reverseList(head))
