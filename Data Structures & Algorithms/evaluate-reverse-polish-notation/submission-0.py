class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s=[]
        for t in tokens:
            if t=="+":
                s.append(s.pop()+s.pop())
            elif t=='*':
                s.append(s.pop()*s.pop())
            elif t=="-":
                b,a=s.pop(),s.pop()
                s.append(a-b)
            elif t=="/":
                b,a=s.pop(),s.pop()
                s.append(int(a/b))
            else:
                s.append(int(t))
        return s[-1]