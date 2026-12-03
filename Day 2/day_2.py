import collections

def read_file(filename):
    str_parse = lambda line: line.strip()
    
    with open(filename, 'r') as f:
        data = list(map(str_parse, f))
    
    return data[0]



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(data):
    seq = 'roygbv'
    idx = 0
    dist = 0

    for ltr in data:
        new_idx = seq.index(ltr)

        dist += new_idx - idx
        if new_idx <= idx:
            dist += len(seq)

        idx = new_idx

    return dist



def part2(data):
    seq = 'roygbv'
    idx = 0
    dist = 0

    counts = collections.Counter(data)

    for ltr in 'r' + seq[-1:0:-1]:
        if ltr in counts:
            new_idx = seq.index(ltr)
            dist += (new_idx - idx - 1) % 6 + 1
            idx = new_idx

            dist += len(seq) * (counts[ltr] - 1)

    return dist



if __name__ == '__main__':
    puzzles = [['test_case.txt',   16, None],
               ['test_case_1.txt', 11, None],
               ['test_case_2.txt', 30, None],
               ['test_case_3.txt', 35, None],
               ['test_case_4.txt', None, 32],
               ['test_case_5.txt', None, 33],
               ['test_case_6.txt', None, 55],
               ['test_case_7.txt', None, 103],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))