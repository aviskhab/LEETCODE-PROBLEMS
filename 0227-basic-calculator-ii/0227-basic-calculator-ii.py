class Solution:
    def calculate(self, s: str) -> int:
        res = 0
        last_term = 0
        num = 0
        op = "+"
        n = len(s)

        for i, ch in enumerate(s):
            if "0" <= ch <= "9":
                num = num * 10 + ord(ch) - 48
            if ch in "+-*/" or i == n - 1:
                if op == "+":
                    res += last_term
                    last_term = num
                elif op == "-":
                    res += last_term
                    last_term = -num
                elif op == "*":
                    last_term *= num
                else:  # op == "/" (exact for 32-bit ints; truncate toward zero)
                    last_term = int(last_term / num)
                op = ch
                num = 0

        return res + last_term