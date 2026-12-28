from graph import Graph
from frontier import Stack
from bfs import reconstruct_path


def dfs(graph, start, goal):
    frontier = Stack()
    parent = {start: None}

     #initialize frontier and visited set
    frontier.push(start)
  
    
    #implement the traversal loop
    while not frontier.is_empty():
        current = frontier.pop()
        if current == goal:
            return reconstruct_path(parent, current)
        
        
        neighbors = sorted(graph.neighbors(current), reverse=True)
        
        for neighbor in neighbors:
            
            if neighbor not in parent:
                parent[neighbor] = current
                frontier.push(neighbor)
            
    return []

g = Graph()
    

g.add_edge("A", "B", 2)
g.add_edge("A", "C", 4)
g.add_edge("B", "C", 1)
g.add_edge("B", "D", 7)
g.add_edge("C", "E", 3)
g.add_edge("D", "E", 2)

disconnected = Graph()
disconnected.add_edge("A", "B", 1)
disconnected.add_edge("B", "C", 1)
disconnected.add_edge("D", "E", 1)

assert dfs(g, "A", "E") == ["A", "B", "D", "E"]
assert dfs(g, "A", "A") == ["A"]
assert dfs(disconnected, "A", "E") == []

print("All DFS tests passed!")
        

    
    
    
    
    
