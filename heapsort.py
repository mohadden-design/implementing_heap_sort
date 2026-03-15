# Day 3
# Heap Sort Implementation
#Explore a sorting algorithm based on the binary heap data structure.
#Write a Python program to implement Heap Sort on an integer array.
# creating Function for heapify subtree
def heapify(arr, n, i):
    largest = i
    left = 2*i + 1
    right = 2*i + 2
# Checking left child
    if left < n and arr[left] > arr[largest]:
        largest = left
# Checking right child
    if right < n and arr[right] > arr[largest]:
        largest = right
# Swapping if needed
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
#root of heapify
        heapify(arr, n, largest)
# creating Heap Sort function
def heap_sort(arr):
    n = len(arr)
# Building max heap
    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)
# Extracting elements
    for i in range(n-1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)
# Example of array
arr = [12, 11, 13, 5, 6, 7]
print("Original array:", arr)
heap_sort(arr)
print("Sorted array:", arr)