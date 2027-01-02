from graph import Graph
from bfs import bfs
from ucs import ucs

import timeit
import statistics
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def generate_grid(n):

    graph = Graph()

    for row in range(n):
        for col in range(n):

            # Create the current vertex
            current_vertex = (row, col)

            # Add vertex to graph
            graph.add_node(current_vertex)

            # Connect to the left neighbor if valid
            if col !=0:
                graph.add_edge(current_vertex, (row, col-1), 1)

            # Connect to the top neighbor if valid
            if row !=0:
                graph.add_edge(current_vertex, (row-1, col), 1)

    return graph

def timing(algorithm, graph, start, goal):

    repeat = 7
    number = 3
    

    # Use timeit.repeat() to measure algorithm execution
    list_times = timeit.repeat(
        lambda: algorithm(graph, start, goal),
        repeat = repeat,
        number = number 
    )
    
    list_median = statistics.median(list_times)/number
    
    return list_median

    
def benchmark():
    
    sizes = [10, 20, 50, 100, 200, 300]
    
    results = []
    
    for n in sizes:
        
        result_dict={}
        
        graph = generate_grid(n)
        start = (0,0)
        goal = (n-1, n-1)
        
        bfs_time = timing(bfs, graph, start, goal)
        ucs_time = timing(ucs, graph, start, goal)
        
        result_dict["Grid Size"] = n
        result_dict["Vertices"] = n**2
        result_dict["Edges"] = 2*n*(n-1)
        result_dict["BFS Time"] = bfs_time
        result_dict["UCS Time"] = ucs_time
        
        results.append(result_dict)
        
    return pd.DataFrame(results)

def polyfit(x, y):
    
    slope, intercept = np.polyfit(x, y, 1)
    
    return slope, intercept

def plot_results(results):

    fig, ax = plt.subplots(2, 2, figsize=(12, 8))

    # Plot 1: Linear runtime comparison
    # ax[0, 0]

    # Plot 2: Log-log runtime comparison
    # ax[0, 1]

    # Plot 3: BFS speedup
    # ax[1, 0]

    # Plot 4: Runtime reduction
    # ax[1, 1]

    fig.tight_layout()

    fig.savefig("bfs_ucs_comparison.png", dpi=300)

    plt.show()


        
        
        
        
        
if __name__=="__main__":
    
    # g = generate_grid(5)

    # assert set(g.neighbors((0, 0))) == {(0, 1), (1, 0)}

    # assert len(g.neighbors((2, 2))) == 4

    # assert len(g.neighbors((0, 2))) == 3

    # bfs_path = bfs(g, (0, 0), (4, 4))
    # ucs_path = ucs(g, (0, 0), (4, 4))

    # assert g.path_cost(bfs_path) == 8
    # assert g.path_cost(ucs_path) == 8

    # print("All grid graph tests passed!")
    
    results = benchmark()
    results["Time Saved"] = results["UCS Time"] - results["BFS Time"]
    results["BFS Speedup"] = results["UCS Time"]/results["BFS Time"]
    results["Runtime Reduction (%)"] = (results["Time Saved"]/results["UCS Time"]) * 100
    print(results.to_string(index=False))
    
    log_vertices = np.log(results["Vertices"])
    log_bfs = np.log(results["BFS Time"])
    log_ucs = np.log(results["UCS Time"])
    
    bfs_slope, bfs_intercept = polyfit(log_vertices, log_bfs)
    print(bfs_slope, bfs_intercept)
    ucs_slope, ucs_intercept = polyfit(log_vertices, log_ucs)
    print(ucs_slope, ucs_intercept)
    
    
    
    
    