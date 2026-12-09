import collections, re
import numpy as np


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
    corners = [key for key,vals in data.items() if len(vals) == 2]
    
    dists0 = get_distances(data, corners[0])
    other_idx = 1 if dists0[corners[1]] <= dists0[corners[2]] else 2  # get nearest other corner's index
    dists1 = get_distances(data, corners[other_idx])
    
    true_points = [(47,30),
                   (29,59),
                   (56,35)]
    
    graph_points = [(dists0[idx], dists1[idx]) for idx in [1,2,3]]
    
    A = np.ones((3,3), dtype=float)
    B = np.ones_like(A)
    
    A[:2] = np.array(graph_points).T
    B[:2] = np.array(true_points).T
    
    transform_mat = B @ np.linalg.inv(A)  # @ is alias for matrix multiplication
    
    graph2026 = np.ones((3,1), dtype=float)
    graph2026[:2, 0] = (dists0[2026], dists1[2026])
    
    true2026 = np.round(transform_mat @ graph2026, 0)
    
    return tuple(int(val) for val in true2026[:2, 0])



def get_distances(data, point_id):
    open_list = collections.deque([(point_id, 0)])
    dists_from_point = dict()
    
    while open_list:
        curr, dist = open_list.popleft()
        
        if curr in dists_from_point:
            continue
        else:
            dists_from_point[curr] = dist
        
        for neighbor in data[curr]:
            if neighbor not in dists_from_point:
                open_list.append((neighbor, dist + 1))
    
    return dists_from_point



if __name__ == '__main__':
    puzzles = [['test_case.txt', 6, None],
               ['puzzle_input.txt', ]]
    
    try:
        import AoC_testing
        AoC_testing.run(puzzles, read_file, solve)
    except ModuleNotFoundError:
        for filename, *_ in puzzles:
            print(solve(read_file(filename)))