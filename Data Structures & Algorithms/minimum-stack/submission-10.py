class MinStack:

    def __init__(self):
        self.stack = []
        self.min = float("inf")

    def push(self, val: int) -> None:
        self.stack.append([val, self.min])
        self.min = min(self.min, val)
        print(self.min)

    def pop(self) -> None:
        self.min = self.stack[-1][1] if len(self.stack) > 0 else float("inf")        
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.min if self.min != float("inf") else 0