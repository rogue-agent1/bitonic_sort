#!/usr/bin/env python3
"""Bitonic sort — parallel-friendly O(n log²n) sorting network."""
import sys, random
comps = 0
def bitonic_sort(arr, up=True):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    first = bitonic_sort(arr[:mid], True)
    second = bitonic_sort(arr[mid:], False)
    return bitonic_merge(first + second, up)
def bitonic_merge(arr, up):
    global comps
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    for i in range(mid):
        comps += 1
        if (arr[i] > arr[i+mid]) == up:
            arr[i], arr[i+mid] = arr[i+mid], arr[i]
    first = bitonic_merge(arr[:mid], up)
    second = bitonic_merge(arr[mid:], up)
    return first + second
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    # Pad to power of 2
    import math; n = 2**math.ceil(math.log2(max(n, 2)))
    arr = random.sample(range(n*5), n)
    print(f"Input:  {arr[:16]}")
    result = bitonic_sort(arr)
    print(f"Sorted: {result[:16]}")
    print(f"N={n}, comparisons={comps}")
