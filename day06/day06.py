import sympy as sp

def dijkstra(connections, start):
    dists = {}
    queue = [(0, start)]
    
    for light in connections.keys():
        if light == start:
            dists[light] = 0
        else:
            dists[light] = float('inf')
            
    while queue:
        dist, light = queue[0]
        queue = queue[1:]
        
        if dist <= dists[light]:
            for light2 in connections[light]:
                if dists[light2] > dist + 1:
                    dists[light2] = dist + 1
                    queue.append((dists[light2], light2))
                    
    return dists
        
def findLocation(connections, target, known, expand=0):
    possiblePoints = []
    dists = dijkstra(connections, target)
    
    for id, point in known:
        for dx in range(dists[id]):
            dy = dists[id] - dx
            possiblePoints.append((point[0] + dx, point[1] + dy))
            possiblePoints.append((point[0] - dx, point[1] + dy))
            possiblePoints.append((point[0] + dx, point[1] - dy))
            possiblePoints.append((point[0] - dx, point[1] - dy))
            
    points = []
    for point in possiblePoints:
        if possiblePoints.count(point) == len(known) and (point not in points):
            points.append(point)
            
    if len(points) == 1:
        return [target, points[0]]
    else:
        if expand:
            for target2 in connections.keys():
                newPoint = findLocation(connections, target2, known)
                if findLocation(connections, target2, known) != None:
                    return findLocation(connections, target, known + [newPoint], expand=1)
        else:
            return None

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
        
    connections = {}
    for line in data:
        line = line.split("-")
        connections[int(line[0])] = line[1].split(",")
        
    inverse = {}
    for light1 in connections.keys():
        for light2 in connections[light1]:
            if light2 in inverse.keys():
                inverse[light2].append(light1)
            else:
                inverse[light2] = [light1]
                
    for light in inverse.keys():
        if int(light) in connections.keys():
            connections[int(light)] += inverse[light]
        else:
            connections[int(light)] = inverse[light]    

    for light in connections.keys():
        for i in range(len(connections[light])):
            connections[light][i] = int(connections[light][i])
        connections[light] = list(set(connections[light]))
    
    border = set()
    for light in connections.keys():
        if len(connections[light]) < 4:
            border.add(light)
         
    old = set()   
    while len(border) > 1:
        next = set()
        for light in border:
            for light2 in connections[light]:
                if (light2 not in old) and (light2 not in border):
                    next.add(light2)
            old.add(light)
        border = next
        
        
    known = [[1, (47, 30)], [2, (29, 59)], [3, (56, 35)]]
    target = 2026
    point = findLocation(connections, target, known, expand=1)
    
    print(list(border)[0])
    print(point[1])
    
    
if __name__ == "__main__":
    main()