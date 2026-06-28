"""
This module contains a simple performance test which
compares the recursive version of Floyds algorithm with the
imperative version
"""

import sys
sys.path.append('../')
from recursion.recursive_floyd import recursive_floyd_warshall
from iterative.iterative_floyd import iterative_floyd
from time import process_time

def performance_test(function_handle):
    """
    A function that performs a simple performance test
    function_handle -> The function which is being tested. 
                       It must take no parameters

    Please complete this function
    """ 

    """
    Records the CPU start time, runs the given function 5000 times,
    then prints the total CPU time elapsed in seconds.
    """
    start = process_time()
    for r in range(5000):
        function_handle()
    end = process_time()
    print(end - start)
    pass
    
print ("Recursion Test Time")
performance_test(lambda: recursive_floyd_warshall(0, 0, 0))

print ("Iterative Test Time")
performance_test(iterative_floyd)

    


