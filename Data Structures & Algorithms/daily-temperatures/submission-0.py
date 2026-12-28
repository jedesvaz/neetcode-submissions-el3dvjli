class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack = []
        res = [0] * len(temperatures)
        for index, ele in enumerate(temperatures):
            while stack and ele > temperatures[stack[-1]]:
                j = stack.pop()
                res[j] = index - j
            stack.append(index)
        return res
        