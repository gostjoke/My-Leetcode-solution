# 2026/09/11
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        freq = [0] * 10
        for d in digits:
            freq[d] += 1
        
        count = 0
        for v in range(1, 10): # cannot be 0
            if freq[v] == 0:
                continue
            freq[v] -= 1
            for t in range(0, 10):
                if freq[t] == 0:
                    continue
                freq[t] -= 1

                for u in range(0, 9, 2): # must be even
                    if freq[u] > 0:
                        count += 1
                    
                freq[t] += 1
            freq[v] += 1
        
        return count
