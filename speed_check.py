import sys
import time
import random
import numpy as np

    
def memory_report(x):
    py_list = [random.random() for _ in range(x)]
    np_arr = np.random.rand(x)
    
    list_bytes = sys.getsizeof(py_list) + sum(sys.getsizeof(x) for x in py_list)
    numpy_bytes = np_arr.nbytes