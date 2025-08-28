# sorting.py

def bubble_sort(arr):
    """Perform Bubble Sort on the list"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # Swap if the element is greater than the next
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
