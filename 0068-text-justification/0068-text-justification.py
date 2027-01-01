from typing import List


class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res: List[str] = []
        n = len(words)
        i = 0

        while i < n:
            # 1) Greedily pack words[i : j] onto the current line
            line_chars = len(words[i])
            j = i + 1
            while j < n and line_chars + len(words[j]) + (j - i) <= maxWidth:
                line_chars += len(words[j])
                j += 1

            gaps = j - i - 1

            # 2) Last line or single-word line -> left-justify
            if j == n or gaps == 0:
                left = " ".join(words[i:j])
                res.append(left + " " * (maxWidth - len(left)))
            else:
                # 3) Middle multi-word line -> even gaps, leftmost `extra` gaps get +1 space
                base, extra = divmod(maxWidth - line_chars, gaps)
                parts: List[str] = []
                for k in range(gaps):
                    parts.append(words[i + k])
                    parts.append(" " * (base + (1 if k < extra else 0)))
                parts.append(words[j - 1])
                res.append("".join(parts))

            i = j

        return res