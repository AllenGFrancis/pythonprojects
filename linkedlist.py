class Node:
    def __init__(self,data=None,next=None):
        self.data = data
        self.next = next

class Linkedlist:
    def __init__(self):
        self.head = None
    def insert_beg(self,data):
        node = Node(data,self.head)
        self.head = node
    def insert_end(self,data):
        if self.head is None:
            self.head = Node(data,None)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data,None)
    def insert_middle(self,data,pos):
        if self.head is None:
            print("The list is empty")
            return
        itr = self.head
        count = 0
        while itr:
            if count == pos-1:

                node = Node(data,itr.next)
                itr.next = node
                return
            itr = itr.next
            count+=1
    def print(self):
        if self.head is None:
            print("List is empty")
            return
        itr=self.head
        llstr = ''
        while itr:
            llstr += str(itr.data) + '-->'
            itr = itr.next

            print(llstr)
if __name__ == '__main__':
    ll=Linkedlist()
    ll.insert_beg(5)
    ll.insert_beg(10)
    ll.insert_end(55)
    ll.insert_beg(99)
    ll.insert_end(100)
    ll.insert_middle(93,2)
    ll.print()