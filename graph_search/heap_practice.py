def left_child(i):
    return 2*i + 1


def right_child(i):
    return 2*i + 2


def parent(i):
    if not i:
        return None
    
    return int((i-1)/2)

def heap_push(heap, value):
    # Append the new value
    heap.append(value)

    # Determine its index
    index_value = len(heap) - 1

    # Implement the sift-up loop
    
    

    pass


assert left_child(0) == 1
assert right_child(0) == 2
assert left_child(2) == 5
assert right_child(2) == 6

assert parent(4) == 1
assert parent(6) == 2
assert parent(0) is None

print("All heap indexing tests passed!")