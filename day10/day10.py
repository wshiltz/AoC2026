PART2 = True

LEFT = (0, -1)
RIGHT = (0, 1)
UP = (-1, 0)
DOWN = (1, 0)

def dijkstra(connections, start):
    dists = {}
    queue = [(0, start)]
    
    for path in connections.keys():
        if path == start:
            dists[path] = 0
        else:
            dists[path] = float('inf')
            
    while queue:
        dist, path = queue[0]
        queue = queue[1:]
        
        if dist <= dists[path]:
            for path2 in list(connections[path].values()):
                if dists[path2] > dist + 1:
                    dists[path2] = dist + 1
                    queue.append((dists[path2], path2))
                    
    return dists

def multipleAstar(connections, starts, goals, heuristic):
    queue = [starts]
    visited = []
    values = {}
    values[tuple(starts)] = (0, 0, 0, None)
    
    while queue:
        queue = sorted(queue, key=lambda x: values[tuple(x)][0])
        current = queue[0]
        queue = queue[1:]
        
        for dir in LEFT, RIGHT, UP, DOWN:
            next = []
            for pos in current:
                next.append(connections[pos][dir])
            
            if next == goals:
                return values[tuple(current)][1] + 1
            elif next not in visited:
                g = values[tuple(current)][1] + 1
                h = []
                for i in range(len(next)):
                    h.append(heuristic[i][next[i]])
                f = g + max(h)
                
                if tuple(next) not in values.keys() or values[tuple(next)][0] > f:
                    values[tuple(next)] = (f, g, h)
                    queue.append(next)
        
        visited.append(current)
            

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    regions = [[]]
    i = 0
    for line in data:
        if line != '':
            regions[i].append(line)
        else:
            regions.append([])
            i += 1        
        
    product = 1
    for region in regions:
        total = 0
        neighbors = {}
        robots = []
        shelters = []
        for i in range(len(region)):
            for j in range(len(region[i])):
                if region[i][j] == '@':
                    robots.append((i, j))
                elif region[i][j] == 'S':
                    shelters.append((i, j))
                    
                if region[i][j] != '#':
                    adjacent = {}
                    for dir in LEFT, RIGHT, UP, DOWN:
                        if region[i+dir[0]][j+dir[1]] != '#':
                            adjacent[dir] = (i+dir[0], j+dir[1])
                        else:
                            adjacent[dir] = (i, j)
                    neighbors[(i, j)] = adjacent
        
        if not PART2:            
            for i in range(len(robots)):
                total += dijkstra(neighbors, robots[i])[shelters[i]]
        else:
            heuristic = []
            for shelter in shelters:
                heuristic.append(dijkstra(neighbors, shelter))
            total = multipleAstar(neighbors, robots, shelters, heuristic)
            
        product *= total
                            
    print(product)
                    
    
if __name__ == "__main__":
    main()