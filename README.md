# Sorting Algorithm Visualizer

## Overview

This project implements and compares three sorting algorithms:
Insertion Sort, Merge Sort, and Heap Sort.

Our goal is to explore how different sorting algorithms perform
under different input sizes and initial data arrangements through
interactive visualization and performance benchmarking.

## Features

- Side-by-side comparison of two sorting algorithms
- Five data types: random, sorted, reverse-sorted, nearly sorted,
  and duplicates
- Multiple input sizes
- Instant mode for measuring actual runtime
- Play mode for step-by-step sorting animation
- Pause, resume, and stop controls
- Real-time comparison, write, and swap counts
- Performance benchmark with five runtime comparison graphs

## Sorting Algorithms

| Algorithm | Best Case | Average Case | Worst Case |
| --- | --- | --- | --- |
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Heap Sort | O(n log n)* | O(n log n) | O(n log n) |

*Heap Sort best-case complexity assumes distinct elements.

We also implemented the Fisher-Yates Shuffle algorithm to
generate randomly ordered datasets.

## How to Run

### Install Dependencies

```bash
python3 -m pip install pygame matplotlib
```

### Interactive Visualizer

```bash
python3 __main__.py
```

1. Select two sorting algorithms.
2. Select a data type and input size.
3. Click Generate Data.
4. Click Instant to compare execution times, or Play to
   visualize the sorting process step by step.

During animation:

- Purple: regular elements
- Yellow: elements being compared
- Blue: elements being written or swapped

### Performance Benchmark

```bash
python3 benchmark.py
```

The benchmark automatically runs the sorting experiments
and saves five performance comparison graphs as PNG files.

## Benchmark Design

- Data types: random, sorted, reverse-sorted, nearly sorted,
  and duplicates
- Input sizes: 100, 1,000, 5,000, and 10,000
- Trials per condition: 10
- Sorting algorithms: 3
- Total sorting runs: 600

For each combination of data type and input size, we conduct
10 trials. During each trial, all three algorithms receive
a copy of the same dataset to ensure a fair comparison.

We calculate the average runtime for each algorithm and
plot the results. Each graph represents one data type,
with input size on the x-axis and average runtime in
milliseconds on the y-axis.

## Key Findings

- Merge Sort and Heap Sort scale better than Insertion Sort
  on large, randomly ordered datasets.
- Reverse-sorted data produces the worst performance for
  Insertion Sort.
- Insertion Sort performs best on already sorted data due
  to its O(n) best-case time complexity.
- Insertion Sort performs relatively well on nearly sorted
  data, especially at smaller input sizes.
- Algorithm performance depends on both input size and
  the initial arrangement of the data.

## Project Structure

| File | Description |
| --- | --- |
| `__main__.py` | Main program and GUI controller |
| `algorithms.py` | Sorting and shuffling implementations |
| `generate_data.py` | Generates different types and sizes of data |
| `animator.py` | Controls animation and tracks operations |
| `visualizer.py` | Renders arrays as bar graphs |
| `button.py` | Reusable button component |
| `dropdown.py` | Reusable dropdown menu component |
| `benchmark.py` | Runs performance experiments and generates graphs |
| `requirements.txt` | Project dependencies |
| `fonts/` | Fonts used in the graphical interface |

## Tools

- Python
- Pygame
- Matplotlib

## Conclusion

Our experimental results are generally consistent with
the theoretical time complexities of the sorting algorithms.
There is no single sorting algorithm that performs best
under every input condition.