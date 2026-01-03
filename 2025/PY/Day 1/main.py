def main():
    res = 0
    cur = int(1e9) + 50
    with open("test.in", "r") as fin:
        for s in fin:
            if not s:
                break

            trn = s[0]
            num = (int)(s[1:])
            pre = cur
            cur += (num if trn == 'R' else -num)
            if cur < pre:
                res += (pre - 1) // 100 - (cur - 1) // 100;
            else:
                res += cur // 100 - pre // 100
                
    with open("test.out", "w") as fout:
        fout.write(str(res))

if __name__ == "__main__":
    main()