import collections, re


def read_file(filename):
    regex = r"\[(.+?)\]"
    regex_parse = lambda line: re.findall(regex, line)
    
    with open(filename, 'r') as f:
        raw_data = list(map(regex_parse, f))[0]
    
    operations = []
    
    for entry in raw_data:
        nums = list(map(int, re.findall("\d+", entry)))
        not_nums = re.findall("[^\d]+", entry)
        
        if not_nums:
            func = create_function(not_nums[0], *nums)
        else:
            func = create_function('', nums[0])
            
        operations.append(func)
    
    return operations



def create_function(name, val1=None, val2=None):
    if name == '':
        assert val1 is not None
        return lambda disp: 10 * disp + val1
    elif name == '*':
        return lambda disp: disp * val1
    elif name == '/':
        return lambda disp: disp // val1
    elif name == '->':
        return lambda disp: int(str(disp).replace(str(val1), str(val2)))
    elif name == 'oct':
        return lambda disp: int(oct(disp)[2:])
    elif name == 'bksp':
        return lambda disp: disp // 10
    else:
        raise ValueError            



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(operations):  # bfs
    open_list = collections.deque([(0, 0)])
    found_nums = set()
    
    while open_list:
        disp, dist = open_list.popleft()
        
        if disp in found_nums:
            continue  # already found this num in <= dist
        else:
            found_nums.add(disp)
        
        if dist == 3:  # end state
            continue
        
        # only <starters> will advance the state if disp = 0        
        for func in operations:
            new_disp = func(disp)
            
            if disp != new_disp:
                open_list.append((new_disp, dist + 1))
    
    return sum(found_nums)



def part2(operations):  # bfs
    open_list = collections.deque([(0, 0)])
    found_nums = set()
    
    while open_list:
        disp, dist = open_list.popleft()
        
        if disp in found_nums:
            continue  # already found this num in <= dist
        else:
            found_nums.add(disp)
        
        # only <starters> will advance the state if disp = 0        
        for func in operations:
            new_disp = func(disp)
            
            if disp != new_disp and new_disp < 10_000:
                open_list.append((new_disp, dist + 1))
    
    return sum(found_nums)



if __name__ == '__main__':
    puzzles = [['test_case.txt', 4268, 35_332_647],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))