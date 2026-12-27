from graph import Graph
from frontier import Queue

def bfs(graph, start, goal):
    
    frontier = Queue()
    # visited = set()
    parent = {start: None}
    
    #initialize frontier and visited set
    frontier.enqueue(start)
    # visited.add(start)
    
    #implement the traversal loop
    while not frontier.is_empty():
        current = frontier.dequeue()
        if current == goal:
            return reconstruct_path(parent, current)
        
        
        neighbors = sorted(graph.neighbors(current))
        
        for neighbor in neighbors:
            
            if neighbor not in parent:
                parent[neighbor] = current
                # visited.add(neighbor)
                frontier.enqueue(neighbor)
            
    return []


def reconstruct_path(parent, goal):

    path = []
    current = goal
    
    while current is not None:
        path.append(current)
        current = parent[current]
        
    path.reverse()
   
    return path
        

    
    
    
    
    return path

if __name__== '__main__':
    
    g = Graph()
        
    
    g.add_edge("A", "B", 2)
    g.add_edge("A","C", 4)
    g.add_edge("B", "C", 1)
    g.add_edge("B", "D", 7)
    g.add_edge("C", "E", 3)
    g.add_edge("D", "E", 2)

    #Test 1
    assert bfs(g, "A", "E") == ["A", "C", "E"]
    assert bfs(g, "A", "D") == ["A", "B", "D"]
    assert bfs(g, "A", "B") == ["A", "B"]
    assert bfs(g, "A", "A") == ["A"]
    print("Standard tests passed!")
    
    #Test 2
    assert bfs(g, "A", "A") == ["A"]
    print("Start equals goal test passed!")
    
    #Test 3
    disconnected = Graph()
    disconnected.add_edge("A", "B", 1)
    disconnected.add_edge("B", "C", 1)
    disconnected.add_edge("D", "E", 1)
    assert bfs(disconnected, "A", "E") == []
    assert bfs(disconnected, "A", "C") == ["A", "B", "C"]
    print("Disconnected graph tests passed!")
    
    #Test 4
    disconnected.add_node("F")
    assert bfs(disconnected, "F", "A") == []
    assert bfs(disconnected, "F", "F") == ["F"]
    print("Isolated vertex tests passed!")
    
    # expected = {
    #     "A": None,
    #     "B": "A",
    #     "C": "A",
    #     "D": "B",
    #     "E": "C"
    #     }
    
    # parent = bfs(g, "A", "E")
    # goal = "E"
    # print(reconstruct_path(parent, goal))
    
    # assert bfs(g, "A", "E") == expected
    
    # print("Parent dictionary test passed!")
    
    # assert reconstruct_path(parent, "E") == ["A", "C", "E"]
    # assert reconstruct_path(parent, "D") == ["A", "B", "D"]
    # assert reconstruct_path(parent, "B") == ["A", "B"]
    # assert reconstruct_path(parent, "A") == ["A"]

    # print("All tests passed!")
    
    
        