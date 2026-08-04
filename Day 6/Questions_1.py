# Write a function find_max(numbers) and 3 unit tests for it:
# a normal list, a list with negative numbers, a single-lin e list
import unittest

def find_max(numbers):
    max = 0
    for n in numbers:
        if(max < n):
            max = n
        else:
            continue
    
    