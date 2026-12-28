def left_child(i):
    return 2*i + 1


def right_child(i):
    return 2*i + 2


def parent(i):
    if not i:
        return None
    
    return ((i-1)//2)

def heap_push(heap, value):
    # Append the new value
    heap.append(value)

    # Determine its index
    value_index = len(heap) - 1

    
    #implement sift up
    parent_index = parent(value_index)
    while parent_index is not None and heap[value_index] < heap[parent_index]:
        
        heap[parent_index], heap[value_index] = heap[value_index], heap[parent_index]
        value_index = parent_index
        parent_index = parent(value_index)
        print(heap)
        
       
        
        


assert left_child(0) == 1
assert right_child(0) == 2
assert left_child(2) == 5
assert right_child(2) == 6

assert parent(4) == 1
assert parent(6) == 2
assert parent(0) is None

print("All heap indexing tests passed!")

heap = [2, 4, 5, 9, 7, 8, 6]

heap_push(heap, 1)
assert heap == [1, 2, 5, 4, 7, 8, 6, 9]

heap_push(heap, 10)
assert heap == [1, 2, 5, 4, 7, 8, 6, 9, 10]

empty_heap = []
heap_push(empty_heap, 5)
assert empty_heap == [5]

print("All heap insertion tests passed!")