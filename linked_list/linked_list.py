from tkinter import N


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, prev_node, val):
        if prev_node is None:
            return
        
        new_node = Node(val)
        # new_node.next now points to prev_node.next
        new_node.next = prev_node.next
        # prev_node.next now points to new_node
        # no impact to previous line
        prev_node.next = new_node

    def delete(self, key):
        temp = self.head
        
        while temp is not None:
            if temp.val == key:
                break
            
            prev = temp
            temp = temp.next

        # this makes no sense
        if temp is None:
            return

        prev.next = temp.next
        temp = None

    def delete_mine(self, key):
        temp = self.head
        
        while temp is not None:
            if temp.val == key:
                prev.next = temp.next
                temp = None
                return
            
            prev = temp
            temp = temp.next

    def search(self, key):
        current = self.head
        while current is not None:
            if current.val == key:
                return True
            
            current = current.next
        return False


class DLNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, val):
        new_node = DLNode(val)
        new_node.next = self.head
        if self.head is not None:
            self.head.prev = new_node
        self.head = new_node

    def insert_after(self, prev_node, val):
        if prev_node is None:
            return
        new_node = DLNode(val)
        new_node.next = prev_node.next
        prev_node.next = new_node
        new_node.prev = prev_node

        if new_node.next is not None:
            new_node.next.prev = new_node

    def delete(self, key):
        temp = self.head
        while temp is not None:
            if temp.val == key:
                if temp.prev is not None:
                    temp.prev.next = temp.next
                else:
                    # this is not okay cz you havent checked is temp.next exists
                    # temp.next.prev = None
                    self.head = temp.next
                if temp.next is not None:
                    temp.next.prev = temp.prev
                return
            
            temp = temp.next

    def search(self, key):
        current = self.head
        while current is not None:
            if current.val == key:
                return True
            current = current.next
        return False





 def reverseListIteratively(self, head: Optional[ListNode]) -> Optional[ListNode]:
    current_node = head
    previous_node = None
    while current_node is not None:
        next_node = current_node.next

        # actual reversal
        current_node.next = previous_node
        previous_node = current_node
        
        current_node = next_node
    return previous_node


def reverseListRecursively(self, head: ListNode) -> ListNode:
    if (not head) or (not head.next):
        return head
    
    p = self.reverseList(head.next)
    head.next.next = head
    head.next = None
    return p

# class Node:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head):
        # TODO: Write your code here
        current_node = head
        previous_node = None
        while current_node:
            if previous_node and previous_node.val == current_node.val:
                previous_node.next = current_node.next
                current_node = current_node.next
            else:
                previous_node = current_node
                current_node = current_node.next
        return head
    

class Solution:
    def mergeTwoLists(self, l1, l2):
        # TODO: Write your code here
        new_list = Node(-1)
        current = new_list
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        current.next = l1 or l2
        return new_list.next
    

# class Node:
#    def __init__(self, val=0, next=None):
#        self.val = val
#        self.next = next

class Solution:
    def swapPairs(self, head: Node) -> Node:
        # TODO: Write your code here
        if not head or not head.next:
            return head
        current_node = head
        previous_node = None
        head = head.next
        # count = 1

        while current_node:
            # count += 1
            # if count == 2:
            if current_node.next:
                next_node = current_node.next
                current_node.next = next_node.next
                next_node.next = current_node
                if previous_node:
                    previous_node.next = next_node
            
            
            # current_node.next = previous_node
            # previous_node.next = next_node
            # current_node = previous_node
            # previous_node = current_node
            # count = 

            previous_node = current_node
            current_node = current_node.next
            
        return head
