class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList():
    def __init__(self,value=None):
        if(not value):
            self.head = self.tail = None
            self.length = 0
            return
        self.head = self.tail = Node(value)
        self.length = 1

    def append(self,value):
        new_Node = Node(value)
        if(self.head is None):
            self.head = new_Node
        else: 
            temp = self.head
            while(temp.next is not None):
                temp = temp.next
            temp.next = new_Node
        self.tail = new_Node
        self.length += 1
        return True

    def prepend(self, value):
        if(self.head is None):
            self.head = self.tail = Node(value)
        else:
            new_Node = Node(value)
            new_Node.next = self.head
            self.head = new_Node
        self.length += 1
        return True

    def pop_first(self):
        if(self.head is None):
            return False
        # if(self.head.next == None):
        #     temp = self.head
        #     self.head = self.tail = None
        #     self.length = 0
        #     return temp
        temp = self.head
        self.head =  self.head.next
        temp.next = None
        self.length -= 1
        if self.length == 0:
            self.head = self.tail = None
        return temp
    
    def get(self, index):  
        if(index < 0 or index > self.length):
            return 
        temp = self.head
        for _ in range(index):
            temp = temp.next
        return temp

    def set_value(self,index, value):
        if(index < 0 or index > self.length):
            return False
        self.get(index).value = value
        return True
    
    def pop(self):
        if(self.head is None):
            return False
        if(self.head.next is None):
            temp = self.head
            self.head = self.tail = None
            self.length = 0
            return temp
        prev = temp = self.head
        while(temp.next):
            prev = temp
            temp = temp.next
        prev.next = None
        self.length -= 1
        return temp

    def insert(self,index,value):
        if(index < 0 or index > self.length):
            return False
        if(index == 0):
            return self.prepend(value)
        if(index == self.length):
            return self.append(value)
        new_Node = Node(value)
        temp = self.get(index=index-1)
        new_Node.next = temp.next
        temp.next = new_Node
        self.length += 1
        return True
    
    def remove(self,index):
        if(index < 0 or index > self.length):
            return 
        if(index == 0):
            return self.pop_first()
        if(index == self.length):
            return self.pop()
        node = self.get(index-1)
        temp = node.next
        node.next = temp.next
        temp.next = None
        return temp

    def print_LL(self):
        temp = self.head
        while(temp):
            print(temp.value)
            temp = temp.next

    def status(self):
        if(self.head is not None):
            print(f"Head: {self.head.value}\nTail: {self.tail.value}\nLength: {self.length}")
        else:
            print(f"Linked List is Empty.")

    def __str__(self):
        temp = self.head
        output = ""
        while temp is not None:
            output  += f"({temp.value})->"
            temp = temp.next
        return output+"None"
    
    def reverse(self):
        prev_Node = None
        self.tail = next_node = self.head
        while next_node:
            curr_Node = next_node
            next_node = curr_Node.next
            curr_Node.next = prev_Node
            prev_Node = curr_Node
        self.head = curr_Node
        return True
    
    def middle_Node(self):
        slow = fast = self.head 
        while fast.next and fast:
            slow = slow.next
            fast = fast.next.next
        return slow

    def has_loop(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

    def remove_duplicates(self): #O(N)
        values = set()
        prev_node = None
        current_node = self.head
        while current_node:
            if current_node.value in values:
                prev_node.next = current_node.next
                current_node.next = None
                self.length -= 1
            else:
                values.add(current_node.value)
                prev_node = current_node
            current_node = prev_node.next
        self.tail = prev_node
        

    def remove_duplicate_(self): #O(N ** 2)
        current = self.head
        while current.next:
            prev = current
            runner = current.next
            while runner:
                if runner.value == current.value:
                    prev.next = runner.next
                    self.length -= 1
                else:
                    prev = prev.next
                runner = runner.next
            current = current.next
        self.tail = current

    def binary_sum(self):
        num = 0 
        current = self.head
        while current:
            num = num * 2 + current.value
            current = current.next
        return num

    def partition_list(self,value):
        prev1 = dummy1 = Node(0)
        prev2 = dummy2 = Node(0)
        current_node = self.head
        while current_node:
            if(current_node.value < value):
                prev1.next = current_node
                prev1 = current_node
                current_node = current_node.next
                prev1.next = None
            else:
                prev2.next = current_node
                prev2 = current_node
                current_node = current_node.next
                prev2.next = None
        prev1.next = dummy2.next
        self.head = dummy1.next
    
    def reverse_range(self,start, end):
        prev = dummy = Node(0)
        prev.next = self.head
        for _ in range(start):
            prev = prev.next
        current = prev.next
        #for _ in range(end-start-1): for exclude end
        for _ in range(end-start):
            to_move = current.next
            current.next = to_move.next
            to_move.next = prev.next
            prev.next = to_move
        self.head = dummy.next
        
    def pair_swap(self):
        if(not(self.head and self.head.next)):
            return False
        dummy = Node(0)
        dummy.next = self.head
        prev = dummy
        current = prev.next
        while(current):
            if(not(current.next)):
                break
            next = current.next
            current.next = next.next
            next.next = current
            prev.next = next
            prev = current
            current = prev.next
        self.head = dummy.next
    
    
        
        
        
                



    
def Kth_Node_End(head, index):
    slow = fast = head
    for _ in range(index):
        fast = fast.next
        if fast is None:
            return None
    while fast:
        fast = fast.next
        slow = slow.next
    return slow
    



my_LL = LinkedList()
my_LL.append(3)
my_LL.append(8)
my_LL.append(5)
my_LL.append(10)
my_LL.append(2)

print(my_LL)
my_LL.pair_swap()
print(my_LL)


        

