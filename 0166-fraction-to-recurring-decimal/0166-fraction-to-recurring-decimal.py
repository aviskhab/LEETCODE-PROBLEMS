class Solution:

  def fractionToDecimal(self, numerator: int, denominator: int) -> str:
    if numerator == 0:
      return "0"

    res = []
    # Negative if and only if signs differ
    if (numerator < 0) ^ (denominator < 0):
      res.append("-")

    num, den = abs(numerator), abs(denominator)

    # Integer part
    q, rem = divmod(num, den)
    res.append(str(q))

    if rem == 0:
      return "".join(res)

    # Fractional part
    res.append(".")
    seen = {}  # remainder -> index in res where its digit will be placed

    while rem != 0:
      if rem in seen:
        res.insert(seen[rem], "(")
        res.append(")")
        break

      seen[rem] = len(res)
      rem *= 10
      digit, rem = divmod(rem, den)
      res.append(str(digit))

    return "".join(res)