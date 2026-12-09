import collections, re


def read_file(filename):
    regex = r"[+-]?\d+|[A-Z]+"
    
    def parse(line):
        matches = re.findall(regex, line)
        for idx,val in enumerate(matches):
            try:
                matches[idx] = int(val)
            except ValueError:
                continue
        
        return matches
    
    with open(filename, 'r') as f:
        data = {line[0]:line[1:] for line in map(parse, f)}
    
    return data



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def solve_node(data, loc):
    val = data[loc]
    if isinstance(val[-1], int):
        return data  # already solved
    elif isinstance(val[1], int):  # offset from other loc
        base = data[val[2]]
        offset = val[:2]
        point = [b + o for b,o in zip(base,offset)]
    else:  # between two other points
        point = [(p1 + p2) // 2 for p1,p2 in zip(data[val[0]], data[val[1]])]
    
    data[loc] = point
    
    return data



def part1(data):
    blockers = collections.defaultdict(list)
    blocked = dict()
    open_list = collections.deque()
    
    for key,val in data.items():
        if isinstance(val[-1], str):
            if isinstance(val[0], str):
                blocks = list(val)
            else:
                blocks = [val[-1]]
            
            blocked[key] = blocks
            
            for loc in blocks:
                blockers[loc].append(key)
        else:
            open_list.append(key)
    
    while open_list:
        loc = open_list.popleft()
        
        for uploc in blockers[loc]:
            b_entry = blocked[uploc]
            b_entry.remove(loc)
            
            if len(b_entry) < 1:  # uploc has become unblocked
                data = solve_node(data, uploc)
                open_list.append(uploc)    
    
    return data['SHOVEL']



def part2(data):
    return



if __name__ == '__main__':
    puzzles = [['test_case.txt', (10_185,13_797), None],
               ['puzzle_input.txt', ]
               ]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))