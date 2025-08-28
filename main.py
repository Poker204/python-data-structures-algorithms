# main.py
from stack import Stack
from sorting import bubble_sort

def main():
    # Test Stack
    print("Testing Stack:")
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.display()
    
    stack.pop()
    stack.peek()
    stack.display()

    # Test Bubble Sort
    print("\nTesting Bubble Sort:")
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original Array: {arr}")
    sorted_arr = bubble_sort(arr)
    print(f"Sorted Array: {sorted_arr}")

if __name__ == "__main__":
    main()
