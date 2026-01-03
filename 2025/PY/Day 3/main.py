import re
import numpy as np

def main():
    sum = 0
    with open("test.in", "r") as fin:
        for number in fin:
            number = re.sub(r'\s+', '', number)
            # \s: space; \w: words (any char, can be digits, _); \W (non-words, ex: !, @, #, -); \: escape -> \. makes "." as a literal char; ".": anything; "*": any number of times; "+": any positive number of times;
            n = len(number)
            dp = np.full((n, 13), 0)
            dp[0][1] = int(number[0])
            dp[0][0] = 0
            for i in range(1, n):
                for j in range(1, 13):
                    dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - 1] * 10 + int(number[i]))
            mx = max(dp[n - 1][:])
            sum += mx
    
    with open("test.out", "w") as fout:
        fout.write(str(sum))

if __name__ == "__main__":
    main()