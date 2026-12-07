import random

data_types = ["random", "sorted", "reverse", "nearly_sorted", "duplicates"]

data_sizes = [100, 1000, 5000, 10000]

num_trials = 10

def generate_data(size, data_type):
    if data_type == "random":
        arr = []

    elif data_type == "sorted":
        arr = []

    elif data_type == "reverse":
        arr = []

    elif data_type == "nearly_sorted":
        arr = []

    elif data_type == "duplicates":
        arr = []

    else:
        raise ValueError("Invalid data type")

    return arr

