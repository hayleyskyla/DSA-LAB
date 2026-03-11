class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.data = data
        self.next = None 

node1 = Node('Buksan mo by Willie Revillame')
head = node1
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
        
insertNodeAtTheBeginning('Ale by The Bloomfileds')
 
 
def traveseLinkedList():
    current = head
    while(current):
        print(current.data, end=" ->")
        current = current.next
        

def insertNodeAtTheEnd(data):
    newNode = Node(data)
    
    if(head == None):
        head ==newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertAfterGivenNode(data, node):
    newNode = Node(data)
    global head
    
    if (head == None):
        head = newNode
    else: 
        current = head.next
        prev = head
        
        while(prev.data != node):
            prev = current 
            current = current.next
            
            if(current == None):
                print('The node does not exist')
                return
            
    newNode.next = current
    prev.next = newNode
    
node1= Node('Buksan mo by Willie Revillame')  
head = node1
insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('Pahina by Cup of Joe')
insertNodeAtTheBeginning('Ikaw Lang Patutunguhan by Amiel Sol')
insertNodeAtTheEnd( 'Museo by Eliza Maturan ')
insertAfterGivenNode('Ikaw Lang Patutunguhan by Amiel Sol', 'Ale by The Bloomfields')
traveseLinkedList()

