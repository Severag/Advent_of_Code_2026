import collections, re


def read_file(filename):
    regex = r"\d+"
    regex_parse = lambda line: list(map(int, re.findall(regex, line)))
    
    with open(filename, 'r') as f:
        raw_data = list(map(regex_parse, f))
    
    graph = collections.defaultdict(set)
    
    for num, *connections in raw_data:
        graph[num].update(connections)
        
        for other in connections:
            graph[other].add(num)
    
    return graph



def solve(data, do_1=True, do_2=True):
    p1 = part1(data) if do_1 else None
    p2 = part2(data) if do_2 else None
    
    return p1, p2



def part1(data):
    edge_dists = dict()  # each node's distance from the edge
    next_ring = set()  # group of nodes that are 1 further inward than the current ones
    dist = 0
    
    for key, vals in data.items():
        if len(vals) < 4:
            edge_dists[key] = dist
            
            next_ring.update(num for num in vals if num not in edge_dists)
            next_ring.discard(key)
    
    while next_ring:
        curr_ring = next_ring
        next_ring = set()
        dist += 1
        
        for node in curr_ring:
            edge_dists[node] = dist
            
            next_ring.update(num for num in data[node] if num not in edge_dists)
            next_ring.discard(node)
    
    return curr_ring.pop()



def part2(data):
    open_list = collections.deque([(2026, 0)])
    dists2026 = dict()
    founds = [False,] * 3
    
    while not all(founds):
        curr, dist = open_list.popleft()
        
        if curr in dists2026:
            continue
        else:
            dists2026[curr] = dist
            
            if 0 < curr < 4:
                founds[curr - 1] = True
        
        for neighbor in data[curr]:
            if neighbor not in dists2026:
                open_list.append((neighbor, dist + 1))
    
    id_dists = [dists2026[val] for val in (1,2,3)]
    min_dist = min(id_dists)
    min_id = id_dists.index(min_dist)
    
    points = [(47,30),  # from problem description
              (29,59),
              (56,35)]
    
    x,y = points[min_id]
    points.pop(min_id)
    id_dists.pop(min_id)
    
    neg_xs = list(range(x - min_dist, x + 1))
    neg_ys = list(range(y - min_dist, y + 1))
    pos_xs = list(range(x, x + min_dist + 1))
    pos_ys = list(range(y, y + min_dist + 1))
    
    perimeter = set(zip(neg_xs[::-1] + neg_xs + pos_xs + pos_xs[::-1], 
                        neg_ys       + pos_ys + neg_ys + pos_ys))
    
    out = []
    for cand in perimeter:
        if all(manhattan_dist(cand, p) == d for p,d in zip(points, id_dists)):
            out.append(cand)
    
    return out



def manhattan_dist(point1, point2):
    return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])



if __name__ == '__main__':
    puzzles = [['test_case.txt', 6, None],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))