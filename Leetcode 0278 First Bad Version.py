# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:
# 2026/12/09

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 0, n
        while r > l:
            mid = (l+r)//2
            if isBadVersion(mid):
                r=mid
            else:
                l=mid+1
        return l
