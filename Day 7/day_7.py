import re
import numpy as np


def read_file(filename):
    regex = r"[+-]?\d+|[A-Z]+"
    
    # get important info from each line, casting to int as able
    def parse(line):
        matches = re.findall(regex, line)
        for idx,val in enumerate(matches):
            try:
                matches[idx] = int(val)
            except ValueError:
                continue
        
        return matches
    
    with open(filename, 'r') as f:
        instructions = list(map(parse, f))
    
    regex = "[A-Z]+"
    with open(filename, 'r') as f:
        names = set(re.findall(regex, f.read()))
        names = np.array(sorted(names))
    
    return instructions, names



def solve(data, do_1=True, do_2=True):
    instructions, names = data
    
    # a row for each instruction (aka equation)
    # a column for each unknown
    A_mat = np.zeros((len(instructions), names.size), dtype=float)
    
    # the 2 columns are x and y coordinates
    b_vec = np.zeros((len(instructions), 2), dtype=float)
    
    for idx,line in enumerate(instructions):
        if isinstance(line[-1], int):  # pure assignment, x = a
            loc_idx = np.searchsorted(names, line[0])
            
            A_mat[idx, loc_idx] = 1
            b_vec[idx] = line[1:]
        elif len(line) == 3:  # [i,j,k]: i is b/n j and k
                              # aka, (j + k) / 2 = i
                              # aka, i - j/2 - k/2 = 0
            coeffs = [1, -0.5, -0.5]
            
            for loc, val in zip(line, coeffs):
                loc_idx = np.searchsorted(names, loc)
                
                A_mat[idx, loc_idx] = val
            
            b_vec[idx, :] = 0
        else:                 # [i,j,k,m]: i = (j,k) + m
                              # aka, i - m = (j,k)
            coeffs = [1, -1]
            
            for loc, val in zip([line[0], line[3]], coeffs):
                loc_idx = np.searchsorted(names, loc)
                
                A_mat[idx, loc_idx] = val
            
            b_vec[idx] = line[1:3]
    
    answer = np.round(np.linalg.lstsq(A_mat, b_vec)[0], 0)
    
    shovel = answer[np.searchsorted(names, 'SHOVEL')]
    x = answer[np.searchsorted(names, 'X')] if do_2 else None
    
    return shovel, x



if __name__ == '__main__':
    puzzles = [['test_case.txt', (10185,13797), None],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))