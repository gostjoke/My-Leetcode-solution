# 2026/12/30
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        seen = {}
        for i in range(len(edges)):
            for j in range(2):
                num = edges[i][j]
                if num not in seen:
                    seen[num] = 1
                else:
                    seen[num] += 1
        max_num = 0
        max_count = 0
        for key, item in seen.items():
            if item > max_count:
                max_count = item
                max_num = key
        return max_num
                    
