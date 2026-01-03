import re

def main():
    cnt = 0
    cand = []
    sum = 0
    with open("test.in", "r") as fin:
        for line in fin:
            ranges = re.split(r',', line)
            for rng in ranges:
                st, en = re.split(r'-', rng)
                for num in range(int(st), int(en) + 1):
                    num_str = str(num)
                    n = len(num_str)
                    for i in range(0, n // 2):
                        if n % (i + 1) != 0:
                            continue
                        substr = num_str[0:i+1]
                        ok = 1
                        for j in range(0, n - i, i + 1):
                            if substr != num_str[j:j+i+1]:
                                ok = 0
                                break
                        if ok == 1:
                            cand.append(num)
                            sum += num
                            break
    with open("test.out", "w") as fout:
        fout.write(str(sum))

if __name__ == "__main__":
    main()