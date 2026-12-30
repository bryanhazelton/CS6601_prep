import random
import timeit
import statistics
import bisect
import heapq
import matplotlib.pyplot as plt
import pandas as pd

def unsorted_list_pq(priorities):
    queue = []

    # Insert all priorities
    for priority in priorities:
        queue.append(priority)

    # Remove all priorities in ascending order
    while queue:
        # TODO: Find the index of the minimum value
        min_index = queue.index(min(queue))
        # TODO: Remove the element at that index
        queue.pop(min_index)
        
# queue = [2, 4, 7, 9]

# bisect.insort(queue, 5)

# print(queue)

#store negative values to amortize removing min value as O(1)

# for priority in [5, 2, 7, 1, 4]:
#     bisect.insort(queue, -priority)
    
# min_priority = -queue.pop()

def sorted_list_pq(priorities):
    queue = []

    # Insert all priorities
    for priority in priorities:
        # TODO: Insert negative priority using bisect
        bisect.insort(queue, -priority)

    # Remove all priorities in ascending original order
    while queue:
        # TODO: Remove minimum original priority
        min_priority = -queue.pop()
        
def heap_pq(priorities):
    queue = []

    # Insert all priorities
    for priority in priorities:
        # TODO: Insert using heapq
        heapq.heappush(queue, priority)

    # Remove all priorities in ascending order
    while queue:
        # TODO: Remove minimum using heapq
        min_priority = heapq.heappop(queue)
        
def benchmark(func, priorities, repeat=5):
    times = timeit.repeat(
        lambda: func(priorities),
        repeat=repeat,
        number=1
    )

    return min(times), statistics.median(times)

if __name__ == "__main__":

    random.seed(42)

    sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]

    implementations = {
        "Unsorted List": unsorted_list_pq,
        "Sorted List": sorted_list_pq,
        "Binary Heap": heap_pq
    }

    results = []

    for n in sizes:

        priorities = [
            random.randint(1, 1000000)
            for _ in range(n)
        ]

        for name, func in implementations.items():

            min_time, median_time = benchmark(
                func, priorities
            )

            results.append({
                "Size": n,
                "Implementation": name,
                "Min Time": min_time,
                "Median Time": median_time
            })

            # print(
            #     f"{name:15s} | "
            #     f"n={n:6d} | "
            #     f"Median={median_time:.8f} s"
            # )
            
    df = pd.DataFrame(results)
    print(df.to_string(index=False))

    comparison = df.pivot(index="Size", columns="Implementation",values="Median Time")
    print(comparison)
    comparison["Heap vs Unsorted Speedup"] = comparison["Unsorted List"]/comparison["Binary Heap"]
    comparison["Heap vs Sorted Speedup"] = comparison["Sorted List"]/comparison["Binary Heap"]
    comparison["Unsorted Runtime Reduction (%)"] = (
        (1 - comparison["Binary Heap"]/comparison["Unsorted List"]) * 100
    )
    comparison["Sorted Runtime Reduction (%)"] = (
        (1 - comparison["Binary Heap"]/comparison["Sorted List"]) * 100
    )
    print(comparison)
    
    #Median execution time
    plt.figure(figsize=(10, 6))

    plt.loglog(
        comparison.index,
        comparison["Unsorted List"],
        marker="o",
        label="Unsorted List"
    )

    plt.loglog(
        comparison.index,
        comparison["Sorted List"],
        marker="s",
        label="Sorted List"
    )

    plt.loglog(
        comparison.index,
        comparison["Binary Heap"],
        marker="^",
        label="Binary Heap"
    )

    plt.xlabel("Number of Elements")
    plt.ylabel("Median Execution Time (seconds)")
    plt.title("Priority Queue Performance Comparison")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.tight_layout()

    plt.savefig("priority_queue_comparison_log.png", dpi=300)
    plt.show()
    
    plt.figure(figsize=(10, 6))
    
    #Speedup Comparison
    plt.loglog(
        comparison.index,
        comparison["Heap vs Unsorted Speedup"],
        marker="o",
        label="Heap vs Unsorted Speedup"
    )

    plt.loglog(
        comparison.index,
        comparison["Heap vs Sorted Speedup"],
        marker="s",
        label="Heap vs Sorted Speedup"
    )

    
    plt.xlabel("Number of Elements")
    plt.ylabel("Speedup Factor")
    plt.title("Binary Heap Speedup Comparison")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.tight_layout()

    plt.savefig("priority_queue_speedup_log.png", dpi=300)
    plt.show()
    
        
        