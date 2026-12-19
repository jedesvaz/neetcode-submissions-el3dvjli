class MinStack:

    def __init__(self):
        self.stack = []
        self.secondary = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        val = min(val, self.secondary[-1] if self.secondary else val )
        self.secondary.append(val)
       

    def pop(self) -> None:
        self.stack.pop()
        self.secondary.pop()

    def top(self) -> int:
        
        return self.stack[-1]
        

    def getMin(self) -> int:

        return self.secondary[-1]
