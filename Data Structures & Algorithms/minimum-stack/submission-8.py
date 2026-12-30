class MinStack:

    def __init__(self):
        self.ss=[]
        self.ms=[]

    def push(self, val: int) -> None:
        self.ss.append(val)
        if not self.ms:
            self.ms.append(val)
        else:
            cm=min(val,self.ms[-1])
            self.ms.append(cm)

    def pop(self) -> None:
        self.ss.pop()
        self.ms.pop()

    def top(self) -> int:
        return self.ss[-1]

    def getMin(self) -> int:
        return self.ms[-1]
        
