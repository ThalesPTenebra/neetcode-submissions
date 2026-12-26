class FreqStack:

    def __init__(self):
        self.freq_map = defaultdict(int)
        self.stack_map = defaultdict(list)
        self.top = 0

    def push(self, val: int) -> None:
        freq = self.freq_map[val]
        freq += 1
        self.freq_map[val] = freq

        if freq > self.top:
            self.top += 1
        
        self.stack_map[freq].append(val)

    def pop(self) -> int:
        deleted = self.stack_map[self.top].pop()
        if len(self.stack_map[self.top]) == 0:
            self.top -= 1
        self.freq_map[deleted] -= 1
        return deleted


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()