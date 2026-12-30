def left_child(i):
    return 2*i + 1


def right_child(i):
    return 2*i + 2


def parent(i):
    # if not i:
    #     return None
    if i == 0:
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
        
def heap_pop(heap):
    # Handle an empty heap
    if not heap:
        raise IndexError("Empty heap")

    # Save the minimum value
   
    min_value = heap[0]

    # Remove the last element
    last = heap.pop()

    # Handle a heap that is now empty
    if not heap:
        return min_value

    # Move the last element to the root
    heap[0] = last

    # Implement sift down

    #current_idx follows root value, swap_idx indicates child to swap
    current_idx = 0
    
    sift_down(heap, current_idx)
    
    return min_value

def sift_down(heap, current_idx):
    # Reuse your existing sift-down logic
    while left_child(current_idx) < len(heap):
            
            left_child_idx = left_child(current_idx)
            right_child_idx = right_child(current_idx)
                
            smallest_idx = left_child_idx
            
            if right_child_idx <= len(heap)-1: 
                if heap[right_child_idx] < heap[left_child_idx]:
                    smallest_idx = right_child_idx
                    
            # satisfy min-heap    
            if heap[current_idx] <= heap[smallest_idx]:
                break
            
            heap[current_idx], heap[smallest_idx] = heap[smallest_idx], heap[current_idx]
            
            current_idx = smallest_idx

def heapify(heap):
    # Process all internal nodes in descending order
    for i in range(len(heap)//2-1, -1, -1):
    # Call sift_down() on each node
        sift_down(heap, i)
    
       
if __name__=="__main__":
                       
    # assert left_child(0) == 1
    # assert right_child(0) == 2
    # assert left_child(2) == 5
    # assert right_child(2) == 6

    # assert parent(4) == 1
    # assert parent(6) == 2
    # assert parent(0) is None

    # print("All heap indexing tests passed!")

    # heap = [2, 4, 5, 9, 7, 8, 6]

    # heap_push(heap, 1)
    # assert heap == [1, 2, 5, 4, 7, 8, 6, 9]

    # heap_push(heap, 10)
    # assert heap == [1, 2, 5, 4, 7, 8, 6, 9, 10]

    # empty_heap = []
    # heap_push(empty_heap, 5)
    # assert empty_heap == [5]

    # print("All heap insertion tests passed!")


    # heap = [2, 4, 5, 9, 7, 8, 6, 15, 12, 10]
    # assert heap_pop(heap) == 2
    # assert heap == [4, 7, 5, 9, 10, 8, 6, 15, 12]

    # # Single element
    # heap = [5]
    # assert heap_pop(heap) == 5
    # assert heap == []

    # # Two elements
    # heap = [3, 7]
    # assert heap_pop(heap) == 3
    # assert heap == [7]

    # # Duplicate values
    # heap = [2, 2, 3]
    # assert heap_pop(heap) == 2
    # assert heap == [2, 3]

    # print("All heap removal tests passed!")
    
    heap = [9, 4, 7, 1, 8, 3, 6]

    heapify(heap)

    assert heap[0] == 1

    # Verify the min-heap property
    for i in range(1, len(heap)):
        assert heap[parent(i)] <= heap[i]

    # Verify ascending removal order
    result = []

    while heap:
        result.append(heap_pop(heap))

    assert result == [1, 3, 4, 6, 7, 8, 9]

    # Edge cases
    heap = []
    heapify(heap)
    assert heap == []

    heap = [5]
    heapify(heap)
    assert heap == [5]

    print("All heapify tests passed!")
    
    
