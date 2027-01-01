from graph import Graph
from ucs import ucs
from bfs import bfs

g = Graph()

g.add_edge("A", "B", 2)
g.add_edge("A", "C", 4)
g.add_edge("B", "C", 1)
g.add_edge("B", "D", 7)
g.add_edge("C", "E", 3)

result = ucs(g, "A", "E")

assert result == ["A", "B", "C", "E"]
assert g.path_cost(result) == 6

print("Test 1 passed!")

g = Graph()

g.add_edge("A", "B", 2)
g.add_edge("B", "C", 3)
g.add_edge("A", "C", 10)

bfs_result = bfs(g, "A", "C")
ucs_result = ucs(g, "A", "C")

assert bfs_result == ["A", "C"]
assert ucs_result == ["A", "B", "C"]

assert g.path_cost(bfs_result) == 10
assert g.path_cost(ucs_result) == 5

print("Test 2 passed!")

g = Graph()

g.add_edge("A", "C", 9)
g.add_edge("A", "B", 2)
g.add_edge("B", "C", 1)
g.add_edge("C", "D", 10)

result = ucs(g, "A", "D")

assert result == ["A", "B", "C", "D"]
assert g.path_cost(result) == 13

print("Test 3 passed!")

g = Graph()

g.add_edge("A", "B", 2)
g.add_edge("C", "D", 3)

assert ucs(g, "A", "D") == []

print("Test 4 passed!")

g = Graph()

g.add_node("A")

assert ucs(g, "A", "A") == ["A"]

print("Test 5 passed!")

g = Graph()

g.add_edge("A", "B", 0)
g.add_edge("B", "C", 0)
g.add_edge("C", "A", 0)
g.add_edge("C", "D", 5)

result = ucs(g, "A", "D")

assert result[0] == "A"
assert result[-1] == "D"
assert g.path_cost(result) == 5

print("Test 6 passed!")