class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()
        if len(s) % 2 != 0:
            return False
        for i in s:
            if i in {'(', '[', '{'}:
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                if i == ')' and stack[-1] != '(':
                    return False
                elif i == ']' and stack[-1] != '[':
                    return False
                elif i == '}' and stack[-1] != '{':
                    return False
                stack.pop()
           
            # if i == ')' and stack[-1] == '(':
            #     stack.pop()
            # elif i == ']' and stack[-1] == '[':
            #     stack.pop()
            # elif i == '}' and stack[-1] == '{':
            #     stack.pop()
        if  len(stack) == 0:  
            return True
        return False
