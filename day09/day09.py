PART2 = True

LEFT = (0, -1)
RIGHT = (0, 1)
UP = (-1, 0)
DOWN = (1, 0)

connectors = {LEFT: ['-', 'F', 'L'], RIGHT: ['-', '7', 'J'], UP: ['|', '7', 'F'], DOWN: ['|', 'J', 'L']}
trueDirs = {'|': [UP, DOWN], '-': [LEFT, RIGHT], 'F': [DOWN, RIGHT], '7': [DOWN, LEFT], 'L': [UP, RIGHT], 'J': [UP, LEFT]}
falseDirs = {'|': [LEFT, RIGHT], '-': [UP, DOWN], 'F': [UP, LEFT], '7': [UP, RIGHT], 'L': [DOWN, LEFT], 'J': [DOWN, RIGHT]}

def deduce(data):
    additions = 1
    while additions > 0:
        additions = 0
        for i in range(len(data)):
            for j in range(len(data[i])):
                if data[i][j] == '.':
                    connections = []
                    blocked = []
                    for dir in LEFT, RIGHT, UP, DOWN:
                        if (i + dir[0] not in range(0, len(data))) or (j + dir[1] not in range(0, len(data[i]))):
                            blocked.append(dir)
                        elif data[i+dir[0]][j+dir[1]] in connectors[dir]:
                            connections.append(dir)
                        elif data[i+dir[0]][j+dir[1]] != '.':
                            blocked.append(dir)
                            
                    if PART2 and len(connections) == 1:
                        dir = connections[0]
                        current = (i + dir[0], j + dir[1])
                        while data[current[0]][current[1]] != '.':
                            for dir2 in trueDirs[data[current[0]][current[1]]]:
                                if dir2 != (0 - dir[0], 0 - dir[1]):
                                    dir = dir2
                                    current = (current[0] + dir[0], current[1] + dir[1])
                                    break
                        
                        for dir in LEFT, RIGHT, UP, DOWN:
                            if (i + dir[0], j + dir[1]) == current:
                                blocked.append(dir)
                            
                    for symbol in trueDirs.keys():
                        if (trueDirs[symbol][0] in connections and trueDirs[symbol][1] in connections) or (falseDirs[symbol][0] in blocked and falseDirs[symbol][1] in blocked):
                            additions += 1
                            data[i][j] = symbol
        
        print(additions)


def main():
    with open("input.txt", "r") as file:
        data = [list(line.strip()) for line in file.readlines()]
    
    for line in data:
        print(''.join(line))
        
    print()
        
    deduce(data)
        
    print()
    
    for line in data:
        print(''.join(line))
        
    print()
    
    times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J':13}
    total = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] in times.keys():
                total += times[data[i][j]] * (1 + i + (j * 1000))
            
    print(total)
    
    
if __name__ == "__main__":
    main()