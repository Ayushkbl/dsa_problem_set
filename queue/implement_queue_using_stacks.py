# Pop from 2nd stack and push in 1st stack only.
# While pop or peek
    # If 2nd stack is empty, pop every element from 1st stack and push to 2nd stack. Pop or peek the last element in 2nd stack
    # If 2nd stack is not empty just, pop or peek from 2nd stack

class MyQueue:

    def __init__(self):
        self.first_stack = []
        self.second_stack = []

    def push(self, x: int) -> None:
        self.first_stack.append(x)

    def pop(self) -> int:
        if not self.second_stack:
            while self.first_stack:
                self.second_stack.append(self.first_stack.pop())

        return self.second_stack.pop()

    def peek(self) -> int:
        if not self.second_stack:
            while self.first_stack:
                self.second_stack.append(self.first_stack.pop())
        
        return self.second_stack[-1]
        

    def empty(self) -> bool:
        return not (self.first_stack or self.second_stack)

# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()