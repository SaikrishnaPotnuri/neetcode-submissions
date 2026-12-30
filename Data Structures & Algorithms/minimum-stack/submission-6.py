class MinStack:

    def __init__(self):
        self.ss=[]

    def push(self, val: int) -> None:
        if not self.ss:
            self.ss.append((val,val))
        else:
            cm=min(val,self.ss[-1][1])
            self.ss.append((val,cm))

    def pop(self) -> None:
        self.ss.pop()

    def top(self) -> int:
        return self.ss[-1][0]

    def getMin(self) -> int:
        return self.ss[-1][-1]
