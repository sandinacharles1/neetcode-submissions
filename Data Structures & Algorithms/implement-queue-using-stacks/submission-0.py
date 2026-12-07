class MyQueue:

    def __init__(self):
        self.stack = []
        #WE want to be able to pop the first value from the stack in O(1) time, but its in the front so its O(n)
        #should we have a reversed stack for peeking? no, we'd have to reverse it every number
        self.output_stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        if not self.output_stack:
            while self.stack: self.output_stack.append(self.stack.pop())
        return self.output_stack.pop(-1)

    def peek(self) -> int:
        if not self.output_stack:
            while self.stack: self.output_stack.append(self.stack.pop())
        return self.output_stack[-1]

    def empty(self) -> bool:
        return not self.stack and not self.output_stack


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()