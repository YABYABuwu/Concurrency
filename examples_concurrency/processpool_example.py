from concurrent.futures import ProcessPoolExecutor


def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    numbers = [20, 21, 22, 23]
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(fib, numbers))
    for n, res in zip(numbers, results):
        print(f"fib({n}) = {res}")
