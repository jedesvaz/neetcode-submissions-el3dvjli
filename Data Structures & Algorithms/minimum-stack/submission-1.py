class MinStack:

    def __init__(self):
        self.stack = []
        self.secondary = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.secondary) == 0 or self.secondary[-1] > val :
            self.secondary.append(val)
        else:
            self.secondary.append(self.secondary[-1])
       

    def pop(self) -> None:
        self.stack.pop()
        self.secondary.pop()

    def top(self) -> int:
        
        return self.stack[-1]
        

    def getMin(self) -> int:

        return self.secondary[-1]
