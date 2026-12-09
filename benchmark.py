import time
import random
import matplotlib.pyplot as plt

from algorithms import InsertionSort, MergeSort, HeapSort
from generate_data import generate_data, data_types, data_sizes, num_trials

random.seed(42)

algorithms = [InsertionSort, MergeSort, HeapSort]


def timed_sort(algorithm_class, arr):
    sorter = algorithm_class()

    start = time.perf_counter()
    result = sorter.algorithm(arr)
    end = time.perf_counter()

    elapsed = (end - start) * 1000

    return result, elapsed

results = {}

for data_type in data_types:
    results[data_type] = {}

    for size in data_sizes:
        times = {}

        for algorithm in algorithms:
            times[algorithm.FRIENDLY_NAME] = []

        for trial in range(num_trials):
            data = generate_data(size, data_type)

            for algorithm in algorithms:
                result, elapsed = timed_sort(
                    algorithm, data.copy()
                )

                assert result == sorted(data)

                times[algorithm.FRIENDLY_NAME].append(elapsed)

        averages = {}

        for name in times:
            averages[name] = sum(times[name]) / len(times[name])

        results[data_type][size] = averages

        print(data_type, size, averages)


for data_type in data_types:
    plt.figure()

    for algorithm in algorithms:
        name = algorithm.FRIENDLY_NAME
        average_times = []

        for size in data_sizes:
            average_times.append(
                results[data_type][size][name]
            )

        plt.plot(data_sizes, average_times, marker="o", label=name)

    plt.title("Sorting Performance: " + data_type)
    plt.xlabel("Data Size")
    plt.ylabel("Average Runtime (ms)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(data_type + ".png")

plt.show()