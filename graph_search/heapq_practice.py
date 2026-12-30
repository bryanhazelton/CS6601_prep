import heapq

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