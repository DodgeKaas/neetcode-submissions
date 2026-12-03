class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None

    
    def get(self, index: int) -> int:
        current = self.head
        i = 0
        while current is not None:
            if i == index:
                return current.val
            current = current.next
            i += 1
        return -1
        

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        return None
        

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return None
        

    def remove(self, index: int) -> bool:
        if self.head is None:
            return False

        if 0 == index:
            removed = self.head
            self.head = self.head.next
        
            if self.head is None:
                self.tail = None
            return True
        
        current = self.head.next
        pre = self.head
        i = 1
        
        while current is not None:
            if i == index:
                pre.next = current.next
                if current == self.tail:
                    self.tail = pre
                return True

            pre = current
            current = current.next
            i += 1

        return False
        

    def getValues(self) -> List[int]:
        current = self.head
        array = []
        while current is not None:
            array.append(current.val)
            current = current.next
        return array
        
