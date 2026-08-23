# 2026/08/22
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        a = set()
        for email in emails:
            e = email.split('@')
            a.add(e[0].replace('.', '').split("+")[0] + "@" + e[1])
        return len(a)
