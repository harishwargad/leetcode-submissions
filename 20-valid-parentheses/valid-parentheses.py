class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {')' : '(', '}' : '{', ']' : '['}
        arr = []

        for i in s:
            if i in '({[':
                arr.append(i)
            elif i in mapping:
                if len(arr) == 0:
                    return False
                elif arr[-1] == mapping[i]:
                    arr.pop()
                else:
                    return False

        return len(arr) == 0