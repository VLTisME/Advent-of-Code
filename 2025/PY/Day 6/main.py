import re

def main():
    arr = []
    with open('test.in', 'r') as fin:
        for line in fin:
            # line = line.strip()
            # ls = re.split(r'\s+', line)
            # if ls[0] not in ('+', '*'):
                # Luu y la cho nay nested loop nhung thuc chat la generator expression nen cai int(num) do chua duoc thuc hien --> list() de force no thuc hien
                # ls = list(int(num) for num in ls)
            arr.append(line)
    n = len(arr)
    m = len(arr[0])
    arr[n - 1] += ' '
    res = 0
    ok = 0
    cnd = []
    for j in range(m - 1, -1, -1):
        num = 0
        ex = 0
        for i in range(0, n - 1):
            if arr[i][j] < '0' or arr[i][j] > '9':
                continue
            # print(arr[i][j], end='')
            num = num * 10 + int(arr[i][j])
            ex = 1
        if ex:
            cnd.append(num)
        if arr[n - 1][j] == '*':
            temp = 1
            for x in cnd:
                temp *= x
            res += temp
            cnd.clear()
        elif arr[n - 1][j] == '+':
            temp = 0
            for x in cnd:
                temp += x
            res += temp
            cnd.clear()
    print(res)
    
if __name__ == '__main__':
    main()