import time

# Slow method using nested loops
def has_duplicates_slow(items):

    for i in range(len(items)):

        for j in range(i + 1, len(items)):

            if items[i] == items[j]:
                return True

    return False

# Fast method using a set
def has_duplicates_fast(items):

    seen = set()

    for x in items:

        if x in seen:
            return True

        seen.add(x)

    return False

# Checking correctness

print("Slow Method")

print(has_duplicates_slow([1, 2, 3, 2]))
print(has_duplicates_slow([1, 2, 3]))

print("\nFast Method")

print(has_duplicates_fast([1, 2, 3, 2]))
print(has_duplicates_fast([1, 2, 3]))

# Comparing execution time

sizes = [5000, 10000, 20000]

for size in sizes:

    data = list(range(size))

    print(f"\nInput Size: {size}")

    # Measuring slow method
    start = time.perf_counter()

    has_duplicates_slow(data)

    end = time.perf_counter()

    slow_time = end - start

    print(f"Slow Method: {slow_time:.6f} seconds")

    # Measuring fast method
    start = time.perf_counter()

    has_duplicates_fast(data)

    end = time.perf_counter()

    fast_time = end - start

    print(f"Fast Method: {fast_time:.6f} seconds")