import sys
import time
import random
import numpy as np

    
def memory_report(x):
    py_list = [random.random() for _ in range(x)]
    np_arr = np.random.rand(x)
    
    list_bytes = sys.getsizeof(py_list) + sum(sys.getsizeof(x) for x in py_list)
    numpy_bytes = np_arr.nbytes
    
    t0 = time.perf_counter()
    _ = [x ** 2 for x in py_list]
    list_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    _ = np_arr ** 2
    numpy_time = time.perf_counter() - t0

    speedup = list_time / numpy_time
    print(f"Speedup (List vs NumPy): {speedup:.1f}x")
    
    list_mb = round(list_bytes / (1024 * 1024), 2)
    numpy_mb = round(numpy_bytes / (1024 * 1024), 2)

    return {
        "list_mb": list_mb,
        "numpy_mb": numpy_mb,
        "speedup": speedup,
    }


if __name__ == "__main__":
    report = memory_report(2_000_000)
    print(report)