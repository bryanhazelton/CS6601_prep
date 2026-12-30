from collections import deque
import heapq
from itertools import count

class Queue: #FIFO
    
    def __init__(self):
        self.queue = deque()
        
    def enqueue(self, node):
        self.queue.append(node)
    
    def dequeue(self):
        item = self.queue.popleft()
        return item
    
    def is_empty(self):
       return not bool(self.queue)
    
    def size(self):
        return len(self.queue)
    
    def peek(self):
        return self.queue[0]

class Stack(): #LIFO
    
    def __init__(self):
        self.stack = []
        
    def push(self, node):
        self.stack.append(node)
    
    def pop(self):
        return self.stack.pop()
    
    def is_empty(self):
        return not bool(self.stack)
    
    def size(self):
        return len(self.stack)
    
    def peek(self):
        return self.stack[-1]
    
class PriorityQueue:

    def __init__(self):
        self.queue = []
        self.counter = count()

    def enqueue(self, priority, node):
        heapq.heappush(self.queue, (priority, next(self.counter), node))
        
    def dequeue(self):
        priority,_,node = heapq.heappop(self.queue)
        return (priority, node)

    def peek(self):
        priority,_,node = self.queue[0]
        return (priority, node)

    def is_empty(self):
        return not bool(self.queue)

    def size(self):
        return len(self.queue)

if __name__== "__main__": 
    # s = Stack()

    # assert s.is_empty()

    # s.push("A")
    # s.push("B")
    # s.push("C")

    # assert s.size() == 3
    # assert s.peek() == "C"
    # assert s.size() == 3
    # assert s.pop() == "C"
    # assert s.pop() == "B"
    # assert s.pop() == "A"
    # assert s.is_empty()

    # print("All stack tests passed!")


    pq = PriorityQueue()

    assert pq.is_empty()
    assert pq.size() == 0

    pq.enqueue(2, "D")
    pq.enqueue(2, "B")
    pq.enqueue(5, "A")
    pq.enqueue(7, "C")
    pq.enqueue(1, "E")

    assert pq.size() == 5
    assert not pq.is_empty()

    # Peek should not remove an element
    assert pq.peek() == (1, "E")
    assert pq.size() == 5

    # Verify priority ordering and FIFO tie-breaking
    assert pq.dequeue() == (1, "E")
    assert pq.dequeue() == (2, "D")
    assert pq.dequeue() == (2, "B")
    assert pq.dequeue() == (5, "A")
    assert pq.dequeue() == (7, "C")

    assert pq.is_empty()
    assert pq.size() == 0

    print("All priority queue tests passed!")
        
