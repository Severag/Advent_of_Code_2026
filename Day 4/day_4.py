import collections, heapq, itertools, re
import numpy as np


def read_file(filename):
    str_parse = lambda line: line.strip()
    
    with open(filename, 'r') as f:
        data = list(map(str_parse, f))
    
    return data



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(data):
    total = 0
    
    for barcode in data:
        cost = 1
        
        while True:
            bins = [''] * cost
            
            for idx,val in enumerate(barcode):
                b_idx = idx % cost
                
                if val == '?':
                    pass
                elif len(bins[b_idx]) < 1:
                    bins[b_idx] = val
                elif bins[b_idx] != val:
                    break
                else:
                    pass
            else:  # no for loop breaks
                break  # found the right cost
            
            cost += 1
        
        total += cost
    
    return total



def part2(data):
    merged = [''.join(data)]
    
    return part1(merged)



if __name__ == '__main__':
    puzzles = [['test_case.txt', 16, None],
               ['test_case_1.txt', None, 16],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))