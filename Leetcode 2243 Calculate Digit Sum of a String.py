# 2026/12/03
class Solution:
    def digitSum(self, s: str, k: int) -> str:
        def recur(s:str)->str:
            if len(s) <= k:
                return s
            a = ""
            tmp = 0
            for index, i in enumerate(s):
                tmp += int(i)
                if (index+1)%k == 0 or index == len(s) - 1:
                    a += str(tmp)
                    tmp = 0
            
            return recur(a)    
        return recur(s)          
        
