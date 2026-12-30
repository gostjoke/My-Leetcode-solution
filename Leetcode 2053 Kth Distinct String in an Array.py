# 2026/12/30
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        viewed = set()
        not_dis = set()

        for s in arr:
            if s not in not_dis:
                not_dis.add(s)
            elif s in not_dis:
                viewed.add(s)
        arr = [s for s in arr if s not in viewed]
        if len(arr) < k:
            return ""
        else:
            return arr[k-1]
