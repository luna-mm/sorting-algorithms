import random

class MergeSort:
    FRIENDLY_NAME = "Merge Sort"
    MOVE_KIND = "write"  # it copies values rather than swapping them
    BIG_O = "𝑂(𝑛 log 𝑛)"  # average case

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

    def steps(self, arr):
        yield from self._merge_steps(arr, 0, len(arr))

    def _merge_steps(self, arr, start, end):
        if end - start <= 1:
            return

        mid = (start + end) // 2

        yield from self._merge_steps(arr, start, mid)
        yield from self._merge_steps(arr, mid, end)

        merged = []
        i, j = start, mid

        while i < mid and j < end:
            yield "compare", (i, j)

            if arr[i] <= arr[j]:
                merged.append(arr[i])
                i += 1
            else:
                merged.append(arr[j])
                j += 1

        merged.extend(arr[i:mid])
        merged.extend(arr[j:end])

        for offset, value in enumerate(merged):
            index = start + offset
            arr[index] = value
            yield "write", (index,)

# sorter = MergeSort()
# print(sorter.algorithm([38, 27, 43, 3, 9, 82, 10]))

class InsertionSort:
    FRIENDLY_NAME = "Insertion Sort"
    MOVE_KIND = "write"
    BIG_O = "𝑂(𝑛²)"  # average case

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

    def steps(self, arr):
        for i in range(1, len(arr)):
            current = arr[i]
            j = i - 1
            while j >= 0:
                yield "compare", (j, j + 1)
                if arr[j] <= current:
                    break
                arr[j + 1] = arr[j]
                yield "write", (j + 1,)
                j -= 1
            arr[j + 1] = current
            yield "write", (j + 1,)

# sorter = InsertionSort()
# print(sorter.algorithm([38, 27, 43, 3, 9, 82, 10]))

class HeapSort:
    FRIENDLY_NAME = "Heap Sort"
    BIG_O = "𝑂(𝑛 log 𝑛)"  # average case

    def algorithm(self, arr):
        n = len(arr)

        # Build a max heap, starting from the last node that has a child
        for i in range(n // 2 - 1, -1, -1):
            self.sift_down(arr, i, n)

        # Move the largest value to the end, then repair the smaller heap
        for end in range(n - 1, 0, -1):
            arr[0], arr[end] = arr[end], arr[0]
            self.sift_down(arr, 0, end)

        return arr

    def sift_down(self, arr, root, size):
        """Move arr[root] down until neither of its children is larger."""
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < size and arr[left] > arr[largest]:
                largest = left
            if right < size and arr[right] > arr[largest]:
                largest = right
            if largest == root:
                return

            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest

    def steps(self, arr):
        """Sort arr in place like algorithm(), pausing after every step.

        Yields (kind, (i, j)), where kind is "compare" (arr[i] is about to be
        compared with arr[j]) or "swap" (arr[i] and arr[j] were just swapped).
        """
        n = len(arr)

        for i in range(n // 2 - 1, -1, -1):
            yield from self._sift_down_steps(arr, i, n)

        for end in range(n - 1, 0, -1):
            arr[0], arr[end] = arr[end], arr[0]
            yield ("swap", (0, end))
            yield from self._sift_down_steps(arr, 0, end)

    def _sift_down_steps(self, arr, root, size):
        # Like sift_down(), but pauses at every comparison and swap.
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < size:
                yield ("compare", (left, largest))
                if arr[left] > arr[largest]:
                    largest = left
            if right < size:
                yield ("compare", (right, largest))
                if arr[right] > arr[largest]:
                    largest = right
            if largest == root:
                return

            arr[root], arr[largest] = arr[largest], arr[root]
            yield ("swap", (root, largest))
            root = largest

class FisherYatesShuffle:
    FRIENDLY_NAME = "Fisher Yates Shuffle"
    BIG_O = "𝑂(𝑛)"  # average case

    def algorithm(self, arr):
        for i in range(len(arr) - 1, 0, -1):
            j = random.randint(0, i)  # includes i, so a value can stay put
            arr[i], arr[j] = arr[j], arr[i]
        return arr