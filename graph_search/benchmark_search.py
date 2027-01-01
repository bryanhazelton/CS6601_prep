from graph import Graph
from bfs import bfs
from ucs import ucs

import timeit
import statistics
import pandas as pd
import matplotlib.pyplot as plt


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

if __name__=="__main__":
    
    g = generate_grid(5)

    assert set(g.neighbors((0, 0))) == {(0, 1), (1, 0)}

    assert len(g.neighbors((2, 2))) == 4

    assert len(g.neighbors((0, 2))) == 3

    bfs_path = bfs(g, (0, 0), (4, 4))
    ucs_path = ucs(g, (0, 0), (4, 4))

    assert g.path_cost(bfs_path) == 8
    assert g.path_cost(ucs_path) == 8

    print("All grid graph tests passed!")
    
    
    
    