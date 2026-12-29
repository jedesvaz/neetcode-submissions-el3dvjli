class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        for i in matrix:
            l, r = 0, len(i)
            if target in i:
                return True
                # m = (l + r) // 2
                # while l < r:
                #     if target > m:
                #         l = m + 1
                #     elif target < m:
                #         r = m - 1
                #     else:
                #         return m
        return False
                


