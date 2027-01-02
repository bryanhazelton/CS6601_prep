from graph import Graph
from frontier import PriorityQueue
from bfs import reconstruct_path


def ucs(graph, start, goal):

    # Initialize frontier
    frontier = PriorityQueue()

    # Initialize best_cost dictionary
    best_cost = {start: 0}

    # Initialize parent dictionary
    parent = {start: None}

    # Insert starting node into frontier
    frontier.enqueue(0,start)
    
  
    while not frontier.is_empty():
        
        current_cost, current = frontier.dequeue()
        
        if current_cost > best_cost[current]:
            # print("Stale entry detected and skipped")
            continue
        
        if current == goal:
            return reconstruct_path(parent, current)
        
        neighbors = sorted(graph.neighbors(current))
        
        for neighbor in neighbors:
            new_cost = current_cost + graph.get_edge_weight(current, neighbor)
            
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                parent[neighbor] = current
                frontier.enqueue(new_cost, neighbor)
                       
    return []