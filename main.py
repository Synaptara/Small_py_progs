def fibonacci_loop(n):
    fib_sequence = [0, 1]
    while len(fib_sequence) < n:
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence

def fibonacci_recursion(n):
    if n <= 0:
        return "Input should be positive integer"
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = [0, 1]
        def recursive_fib(n):
            if len(fib_sequence) == n:
                return
            fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
            recursive_fib(n)
        recursive_fib(n)
        return fib_sequence

def main():
    n = 10
    print(f"Fibonacci series using loop: {fibonacci_loop(n)}")
    print(f"Fibonacci series using recursion: {fibonacci_recursion(n)}")

if __name__ == "__main__":
    main()