class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val < list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    tail.next = list1 if list1 else list2
    return dummy.next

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
list1 = build_list([1,2,4])
list2 = build_list([1,3,4])
merged = mergeTwoLists(list1, list2)
print(to_list(merged))   

# Example 2
list1 = build_list([])
list2 = build_list([])
merged = mergeTwoLists(list1, list2)
print(to_list(merged))   

# Example 3
list1 = build_list([])
list2 = build_list([0])
merged = mergeTwoLists(list1, list2)
print(to_list(merged))  
