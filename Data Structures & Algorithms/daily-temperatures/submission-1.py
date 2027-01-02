class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []  # Stores indices of days waiting for a warmer temperature

        for i, temp in enumerate(temperatures):
            # Peek at the top of the stack; pop while today is warmer
            while stack and temp > temperatures[stack[-1]]:
                prev_day = stack.pop()
                res[prev_day] = i - prev_day
            
            stack.append(i)

        return res
