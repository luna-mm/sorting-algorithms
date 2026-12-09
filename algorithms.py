import random

class MergeSort:
    FRIENDLY_NAME = "Merge Sort"

    def __init__(self):
        pass

    def algorithm(self, arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left_half = self.algorithm(arr[:mid])
        right_half = self.algorithm(arr[mid:])
        return self.merge(left_half, right_half)

    def merge(self, left, right):
        sorted = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                sorted.append(left[i])
                i += 1
            else:
                sorted.append(right[j])
                j += 1
        sorted.extend(left[i:])
        sorted.extend(right[j:])
        return sorted

sorter = MergeSort()
print(sorter.algorithm([38, 27, 43, 3, 9, 82, 10]))

class InsertionSort:
    FRIENDLY_NAME = "Insertion Sort"

    def __init__(self):
        pass

    def algorithm(self, arr):
        for i in range(1, len(arr)):
            current = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > current:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = current
        return arr

sorter = InsertionSort()
print(sorter.algorithm([38, 27, 43, 3, 9, 82, 10]))

class HeapSort:
    FRIENDLY_NAME = "Heap Sort"
    
    def __init__(self):
        super().__init__("HeapSort")

    def algorithm(self):
        ...

class FisherYatesShuffle:
    def algorithm(self, arr):
        for i in range(len(arr) - 1, 0, -1):
            j = random.randint(0, i)  # includes i, so a value can stay put
            arr[i], arr[j] = arr[j], arr[i]