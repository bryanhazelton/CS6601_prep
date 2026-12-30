import heapq
from itertools import count

heap = []

values = [9, 4, 7, 1, 8, 3, 6]

for value in values:
    heapq.heappush(heap, value)
    print(heap)

print("Final heap:", heap)

while heap:
    print(heapq.heappop(heap))
    
heap = [9, 4, 7, 1, 8, 3, 6]

heapq.heapify(heap)

print(heap)

# Exercise 6A - Priority queues with tuples

frontier = []

heapq.heappush(frontier, (5, "A"))
heapq.heappush(frontier, (2, "B"))
heapq.heappush(frontier, (7, "C"))
heapq.heappush(frontier, (2, "D"))

while frontier:
    print(heapq.heappop(frontier))
    


frontier = []
counter = count()

heapq.heappush(frontier, (2, next(counter), "D"))
heapq.heappush(frontier, (2, next(counter), "B"))
heapq.heappush(frontier, (5, next(counter), "A"))
heapq.heappush(frontier, (7, next(counter), "C"))
heapq.heappush(frontier, (1, next(counter), "E"))

while frontier:
    print(heapq.heappop(frontier))