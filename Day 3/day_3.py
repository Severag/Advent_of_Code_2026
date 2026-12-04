import itertools


def read_file(filename):
    data = []
    char_parse = lambda char: char == '#'
    str_parse = lambda line: list(map(char_parse, line))
    
    with open(filename, 'r') as f:
        data = list(map(str_parse, f.read().splitlines()))
    
    return data



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(data):
    row_indices = range(0, len(data) - 1)
    col_indices = range(0, len(data[0]) - 1)
    trees = 0
    
    for r0, c0 in itertools.product(row_indices, col_indices):
        if not data[r0][c0]:
            continue
        
        limit = min(len(data) - r0, len(data[0]) - c0)
        
        for offset in range(1, limit):
            r1, c1 = (r0 + offset, c0 + offset)
            corners = [(r0, c1), (r1, c0), (r1, c1)]
            
            for (r_, c_) in corners:
                if not data[r_][c_]:
                    break
            else:  # no breaks
                trees += 1
    
    return trees



def part2(data):
    row_indices = range(0, len(data) - 1)
    col_indices = range(0, len(data[0]) - 1)
    trees = 0
    
    for r0, c0 in itertools.product(row_indices, col_indices):
        limit = min(len(data) - r0, len(data[0]) - c0)
        
        for offset in range(1, limit):
            r1, c1 = (r0 + offset, c0 + offset)
            corners = [[r0, c0], [r0, c1], [r1, c1], [r1, c0]]
            
            if offset == 4:
                trees += 0
            
            trees += check_rotations(data, corners, offset)
    
    return trees



def check_rotations(data, points, width):
    trees = 0
    
    for offset in range(0, width):
        if offset > 0:
            points[0][1] += 1
            points[1][0] += 1
            points[2][1] -= 1
            points[3][0] -= 1
        
        for (r_, c_) in points:
            if not data[r_][c_]:
                break
        else:  # no breaks
            trees += 1
    
    return trees



if __name__ == '__main__':
    puzzles = [['test_case.txt',    5, None],
               ['test_case_1.txt', 30, None],
               ['test_case_2.txt', None,  5],
               ['test_case_3.txt', None, 196],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))