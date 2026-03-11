class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def hasCycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

def build_list(values, pos):
    head = None
    nodes = []
    for val in reversed(values):
        head = ListNode(val, head)
        nodes.insert(0, head)
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return head


head = build_list([3,2,0,-4], 1)
print(hasCycle(head))   

head = build_list([1,2], 0)
print(hasCycle(head))   

head = build_list([1], -1)
print(hasCycle(head))   
