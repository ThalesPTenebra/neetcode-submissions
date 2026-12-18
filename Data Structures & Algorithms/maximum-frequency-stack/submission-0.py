class FreqStack:

    def __init__(self):
        self.max_freq = 0
        self.freq_map = defaultdict(int)
        self.count = defaultdict(list)

    def push(self, val: int) -> None:
        self.freq_map[val] += 1
        cur_freq = self.freq_map[val]
        self.count[cur_freq].append(val)
        self.max_freq = max(cur_freq, self.max_freq)        

    def pop(self) -> int:
        deleted = self.count[self.max_freq].pop()
        if len(self.count[self.max_freq]) == 0:
            self.max_freq -= 1
        self.freq_map[deleted] -= 1
        return deleted


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()