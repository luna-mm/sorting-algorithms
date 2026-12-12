import random
from algorithms import FisherYatesShuffle

data_types = ["random", "sorted", "reverse", "nearly_sorted", "duplicates"]

data_sizes = [100, 1000, 5000, 10000]
demo_sizes = [20, 100, 1000, 5000, 10000]

num_trials = 10


def generate_data(size, data_type):
    if data_type == "random":
        arr = list(range(size))
        shuffler = FisherYatesShuffle()
        arr = shuffler.algorithm(arr)

    elif data_type == "sorted":
        arr = list(range(size))

    elif data_type == "reverse":
        arr = list(range(size - 1, -1, -1))

    elif data_type == "nearly_sorted":
        arr = list(range(size))
        for i in range(max(1, size // 100)):
            a, b = random.sample(range(size), 2)
            arr[a], arr[b] = arr[b], arr[a]

    elif data_type == "duplicates":
        arr = []
        for i in range(size):
            arr.append(random.randint(0, 9))

    else:
        raise ValueError("Invalid data type")

    return arr
