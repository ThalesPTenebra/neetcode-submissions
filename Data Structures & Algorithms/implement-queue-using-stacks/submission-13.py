class MyQueue:
    # 
    # 2 1
    # 1 2 3
    def __init__(self):
        self.stack = []
        self.stack2 = []

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        if not self.stack2:
            while self.stack:
                ele = self.stack.pop()
                self.stack2.append(ele)
        return self.stack2.pop()

    def peek(self) -> int:
        if not self.stack2:
            while self.stack:
                ele = self.stack.pop()
                self.stack2.append(ele)
        return self.stack2[-1]        

    def empty(self) -> bool:
        return len(self.stack) == 0 and len(self.stack2) == 0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()