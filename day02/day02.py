PART = 2

def getDist(positions, start, dest):
    dist = positions[dest] - positions[start]
                        
    if dist <= 0:
        dist += len(positions.keys())
        
    return dist

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()][0]
        
    positions = {}
    pattern = "roygbv"
    
    for i in range(0, len(pattern)):
        positions[pattern[i]] = i + 1
    
    counts = {}
    for item in data:
        if item in counts.keys():
            counts[item] += 1
        else:
            counts[item] = 1
        
    if PART == 2:
        newData = ""
        current = pattern[0]
        while len(counts.keys()) != 0:
            next = None
            longest = 0
            for key in counts.keys():
                if getDist(positions, current, key) > longest:
                    next = key
                    longest = getDist(positions, current, key)
                    
            current = next
            num = counts.pop(next)
            newData += next * num
                    
        data = newData
        
    totalDist = getDist(positions, pattern[0], data[0])

    for i in range(0, len(data) - 1):
        totalDist += getDist(positions, data[i], data[i+1])
            
    print(totalDist)
    
if __name__ == "__main__":
    main()