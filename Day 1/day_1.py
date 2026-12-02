import collections


def read_file(filename):
    num_parse = lambda line: int(line.strip())
    
    with open(filename, 'r') as f:
        data = list(map(num_parse, f))
    
    return data



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(data):
    counts = collections.Counter(data)
    
    total = 1
    for (id, num) in counts.most_common(3):
        total *= id
    
    return total



def part2(data):
    counts = collections.Counter(data)
    
    total = 1
    for (id, num) in counts.most_common()[-1:-4:-1]:
        total *= id
    
    return total



if __name__ == '__main__':
    puzzles = [['test_case.txt', 186_276, 193_050],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))