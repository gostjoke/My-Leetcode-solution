# 2026/12/15
class Solution:
  def canAliceWin(self, n: int) -> bool:
      """
      10: n < 10   :f    
      9: 10 =< n < 19 :t
      8: 19 =< n < 27 :f
      7: 27 =< n < 34 :t
      6: 34 =< n < 40 :f
      5: 40 =< n < 45 :t
      4: 45 =< n < 49 :f
      3: 49 =< n < 52 :t
      """
      if n < 10:
          return False
      if 10 <= n < 19:
          return True
      if 19 <= n < 27:
          return False
      if 27 <= n < 34:
          return True
      if 34 <= n < 40:
          return False
      if 40 <= n < 45:
          return True
      if 45 <= n < 49:
          return False
      if 49 <= n < 52:
          return True

    
