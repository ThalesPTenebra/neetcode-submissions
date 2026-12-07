class MinStack:
    # [1,-inf] [2, 1]
    def __init__(self):
        self.q = []
        self.min = float("-inf")

    def push(self, val: int) -> None:
        self.q.append([val, self.min])
        self.min = min(self.min, val) if self.min != float("-inf") else val

    def pop(self) -> None:
        self.min = self.q[-1][1]
        self.q.pop()

    def top(self) -> int:
        return self.q[-1][0]

    def getMin(self) -> int:
        return self.min if self.min != float("-inf") else 0
        