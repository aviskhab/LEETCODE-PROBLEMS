class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        res = 0
        num = 0
        sign = 1

        for ch in s:
            if "0" <= ch <= "9":
                num = num * 10 + ord(ch) - 48
            elif ch == "+":
                res += sign * num
                num = 0
                sign = 1
            elif ch == "-":
                res += sign * num
                num = 0
                sign = -1
            elif ch == "(":
                stack.append(res)
                stack.append(sign)
                res = 0
                sign = 1
            elif ch == ")":
                res += sign * num
                num = 0
                res *= stack.pop()  # outer sign
                res += stack.pop()  # outer result

        return res + sign * num