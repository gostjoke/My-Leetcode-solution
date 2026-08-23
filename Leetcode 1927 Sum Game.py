# 2026/08/22
class Solution:
    def sumGame(self, num: str) -> bool:
        
        n = int(len(num)/2)
        qm = balance = 0 # means left qm
        for i, j in zip(num[:n], num[n:]):
            if i == "?":
                qm += 1
            else:
                balance += int(i)
            if j == "?":
                qm -= 1
            else:
                balance -= int(j)
        # if ? is odd Alice must win
        # print(qm, balance)

        return 2*balance + 9*qm != 0
