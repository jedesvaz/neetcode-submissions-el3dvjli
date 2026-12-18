class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {'+', '-', '*', '/'}
        for i in tokens:
            if i in operations:
                ele2 = stack.pop()
                ele1 = stack.pop()
              
                if i == '+':
                    
                    
                    
                    stack.append(ele1 + ele2)
                    
                elif i == '-':
                    
                
                    
                    stack.append(ele1 - ele2)
                elif i == '*':
                    
                    stack.append(ele1 * ele2)
                elif i == '/':
                    
                    stack.append(int(ele1 / ele2))
            else:
                    
                stack.append(int(i))
        return stack[-1]

