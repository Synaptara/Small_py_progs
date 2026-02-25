# Fibonacci Series Generator
======================================================

## Overview
--------

The Fibonacci series is a sequence of numbers in which each number is the sum of the two preceding ones, usually starting with 0 and 1. This project provides a simple and efficient implementation of a Fibonacci series generator using both iterative (loop-based) and recursive approaches.

## Table of Contents
-----------------

1. [Introduction](#introduction)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Implementation](#implementation)
6. [Example Use Cases](#example-use-cases)
7. [Testing](#testing)
8. [Contributing](#contributing)
9. [License](#license)

## Introduction
------------

The Fibonacci series is a fundamental concept in mathematics and computer science, with numerous applications in fields such as algorithms, data structures, and optimization problems. This project aims to provide a clear and concise implementation of a Fibonacci series generator, showcasing both iterative and recursive approaches.

## Prerequisites
-------------

* Python 3.8+
* Basic understanding of programming concepts (loops, recursion, functions)

## Installation
------------

1. Clone the repository: `git clone https://github.com/your-username/fibonacci-series.git`
2. Navigate to the project directory: `cd fibonacci-series`
3. Install dependencies: `pip install -r requirements.txt`

## Usage
-----

The project provides two main functions:

* `fibonacci_loop(n)`: Generates the Fibonacci series up to the `n`-th term using a loop-based approach.
* `fibonacci_recursion(n)`: Generates the Fibonacci series up to the `n`-th term using a recursive approach.

Example usage:
```python
from fibonacci import fibonacci_loop, fibonacci_recursion

# Generate Fibonacci series up to the 10th term using a loop
print(fibonacci_loop(10))

# Generate Fibonacci series up to the 10th term using recursion
print(fibonacci_recursion(10))
```

## Implementation
--------------

### Iterative Approach (Loop-Based)

The iterative approach uses a simple loop to generate the Fibonacci series. The basic idea is to keep track of the last two numbers in the series and add them to generate the next number.

```python
def fibonacci_loop(n):
    """
    Generates the Fibonacci series up to the n-th term using a loop-based approach.

    Args:
        n (int): The number of terms to generate.

    Returns:
        list: The Fibonacci series up to the n-th term.
    """
    fib_sequence = [0, 1]
    while len(fib_sequence) < n:
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence
```

### Recursive Approach

The recursive approach uses function calls to generate the Fibonacci series. The basic idea is to define a function that calls itself to generate the next number in the series.

```python
def fibonacci_recursion(n):
    """
    Generates the Fibonacci series up to the n-th term using a recursive approach.

    Args:
        n (int): The number of terms to generate.

    Returns:
        list: The Fibonacci series up to the n-th term.
    """
    def fib_recursive(n):
        if n <= 1:
            return n
        return fib_recursive(n-1) + fib_recursive(n-2)

    return [fib_recursive(i) for i in range(n)]
```

## Example Use Cases
--------------------

* Generating the Fibonacci series for a given number of terms
* Using the Fibonacci series in algorithms and data structures
* Demonstrating the difference between iterative and recursive approaches

## Testing
-------

The project includes a comprehensive test suite to ensure the correctness of the implementation. To run the tests, execute the following command:
```bash
python -m unittest test_fibonacci.py
```

## Contributing
------------

Contributions are welcome! To contribute, please fork the repository, make your changes, and submit a pull request.

## License
-------

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
```