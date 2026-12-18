class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {'+', '-', '*', '/'}
        for i in tokens:
            if i in operations:
                ele2 = int(stack.pop())
                ele1 = int(stack.pop())
                
            if i == '+':
                
                
                print(ele1)
                print(ele2)
                suma = ele1 + ele2
                stack.append(suma)
                
            elif i == '-':
                
                resta = ele1 - ele2
                
                stack.append(resta)
            elif i == '*':
                
                multi = ele1 * ele2
                stack.append(multi)
            elif i == '/':
                
                divi = ele1 / ele2
                stack.append(int(divi))
                print(divi)
            else:
                
                stack.append(i)
        return int(stack[-1])

