def parse_data(data):
    """
    input: raw data
    output: return shapes, regions
    where: shapes = [[1:9],...]
        and regions = [wide, long, a, b, c, d, e, f]
    """
    
    shapes = [[None]] * 6
    regions = []
    lines = data.splitlines()
    reg = -1
    for i in range(len(lines)):
        lines[i] = lines[i].strip()
        if not lines[i]: continue
        if lines[i][1] == ':':
            reg += 1
            shape = list()
            for j in range(1, 4):
                cnt = 0
                for cell in lines[i + j]:
                    if cell == '#':
                        shape.append(1)
                    else:
                        shape.append(0)
            shapes[reg] = shape
        elif 'x' in lines[i]:
            dat = [int(num) for num in lines[i].replace(':', '').replace('x', ' ').split()]
            regions.append(dat)
    
    # print(shapes, '\n', regions)
    return shapes, regions

def part_1(data):
    shapes, regions = parse_data(data)
    res = 0
    for i in range(len(regions)):
        area = regions[i][0] * regions[i][1]
        sum_pix = 0
        for j in range(2, 8):
            sum_pix += sum(shapes[j - 2]) * regions[i][j]
        if sum_pix < area:
            res += 1
        # print(f"{i} and {sum_pix} and {area}\n")
    with open('test.out', 'w') as fout:
        fout.write(str(res))

def part_2(data):
    pass

def main():
    data = str()
    with open('test.in', 'r') as fin:
        for line in fin:
            data += line

    part_1(data)
    # part_2(data)

if __name__ == "__main__":
    main()