# stack.py

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        """Push an item onto the stack"""
        self.stack.append(item)
        print(f'Pushed {item} onto the stack.')

    def pop(self):
        """Pop an item off the stack"""
        if not self.is_empty():
            popped_item = self.stack.pop()
            print(f'Popped {popped_item} from the stack.')
            return popped_item
        else:
            print("Stack is empty. Cannot pop.")
            return None

    def peek(self):
        """Peek at the top item of the stack"""
        if not self.is_empty():
            return self.stack[-1]
        else:
            print("Stack is empty.")
            return None

    def is_empty(self):
        """Check if the stack is empty"""
        return len(self.stack) == 0

    def size(self):
        """Return the size of the stack"""
        return len(self.stack)

    def display(self):
        """Display the elements of the stack"""
        print(f"Stack: {self.stack}")
