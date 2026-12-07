class InsertionSort:
    def __init__(self):
        super().__init__("InsertionSort")

    def algorithm(self, arr):
        for i in range(1, len(arr)):
            key = arr[i]
            j = i-1