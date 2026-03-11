class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middleNode(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def build_list(values):
    head = None
    for val in reversed(values):
        head = ListNode(val, head)
    return head


def to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res

# Example 1
head = build_list([1,2,3,4,5])
mid = middleNode(head)
print(to_list(mid))   

# Example 2
head = build_list([1,2,3,4,5,6])
mid = middleNode(head)
print(to_list(mid))   
