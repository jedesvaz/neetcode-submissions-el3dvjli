class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {'+', '-', '*', '/'}
        for i in tokens:
            if i == '+':
                
                
                sumando2 = stack.pop()
                sumando1 = stack.pop()
                suma = int(sumando1) + int(sumando2)
                stack.append(str(suma))
                
            elif i == '-':
                sustraendo = stack.pop()
                minuendo = stack.pop()
                resta = int(minuendo) - int(sustraendo)
                
                stack.append(str(resta))
            elif i == '*':
                top = stack.pop()
                multi = int(stack[-1]) * int(top)
                stack.append(str(multi))
            elif i == '/':
                divisor = stack.pop()
                dividendo = stack.pop()
                divi = int(dividendo) / int(divisor)
                stack.append(str(int(divi)))
            else:
                
                stack.append(i)
        return int(stack[-1])

