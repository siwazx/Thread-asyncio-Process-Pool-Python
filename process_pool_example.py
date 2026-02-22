from concurrent.futures import ProcessPoolExecutor
import time

def calculate_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total

def main():
    numbers = [10_000_000, 10_000_000, 10_000_000]

    start = time.time()

    with ProcessPoolExecutor() as executor:
        results = list(executor.map(calculate_sum, numbers))

    end = time.time()

    print("Results:", results)
    print("Time taken:", end - start)

if __name__ == "__main__":
    main()