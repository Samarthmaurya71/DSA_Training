class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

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

head = build_list([1,2,3,4,5])
new_head = reverse_list(head)
print(to_list(new_head))   
