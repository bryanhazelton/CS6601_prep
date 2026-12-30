import random
import timeit
import statistics
import bisect
import matplotlib.pyplot as plt

from frontier import PriorityQueue


def unsorted_list_pq(priorities):
    queue = []

    # Insert all priorities
    for priority in priorities:
        queue.append(priority)

    # Remove all priorities in ascending order
    while queue:
        # TODO: Find the index of the minimum value

        # TODO: Remove the element at that index
        pass