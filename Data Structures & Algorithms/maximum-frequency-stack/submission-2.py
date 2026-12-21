class FreqStack:

    def __init__(self):
        # freqMap = {5: 2, 7: 1}
        # stack_map = {1: push(5), 2: push(2) 1: push(7)}
        # 5 7 4
        self.top = 0
        self.freq = defaultdict(int)
        self.stack_map = defaultdict(list)

    def push(self, val: int) -> None:
        self.freq[val] += 1
        c_freq = self.freq[val]
        self.stack_map[c_freq].append(val)
        self.top = max(self.top, c_freq)

    def pop(self) -> int:
        deleted = self.stack_map[self.top].pop()
        if len(self.stack_map[self.top]) == 0:
            self.top -= 1
        self.freq[deleted] -= 1
        return deleted


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()