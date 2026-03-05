from collections import defaultdict

OPENING_PARENTHESES = ['(', '{', '[']
PARENTHESES_MAP = {
    ')': '(',
    '}': '{',
    ']': '['
}


class Solution1:

    def isValid(self, s: str) -> bool:
        parentheses_count = defaultdict(int)
        for p in s:
            if p in OPENING_PARENTHESES:
                parentheses_count[p] += 1
            elif p in PARENTHESES_MAP:
                parentheses_count[PARENTHESES_MAP[p]] -= 1
            else:
                return False
        return all([v == 0 for v in parentheses_count.values()])


class Solution2:

    def isValid(self, s: str) -> bool:
        checker = []
        for p in s:
            if p not in PARENTHESES_MAP:
                checker.append(p)
            elif p in PARENTHESES_MAP:
                opener = checker and checker[-1]
                if PARENTHESES_MAP[p] == opener:
                    checker.pop()
                    continue
                return False
            else:
                return False
        return not bool(checker)


class Solution3:

    def isValid(self, s: str) -> bool:
        checker = []
        for p in s:
            if p not in PARENTHESES_MAP:
                checker.append(p)
            else:
                if not checker:
                    return False
                opener = checker.pop()
                if PARENTHESES_MAP[p] != opener:
                    return False
        return not bool(checker)
