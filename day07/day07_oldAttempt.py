# An initial attempt from before I considered using systems of equations
# findLocation was used for the initial part 1 solve, fromChainBFS was intended to solve part 2 by finding distances between points with a BFS
# However, a BFS using FROM statements alone wasn't enough, and a very complicated version using the BETWEEN statements and recursion would have been needed

BETWEEN = 0
FROM = 1

def findLocation(dict, target):
    print(target)
    if dict[target][0] == "between":
        x1, y1 = findLocation(dict, dict[target][1])
        x2, y2 = findLocation(dict, dict[target][3])
        print(f"between {dict[target][1]} ({x1}, {y1}) and {dict[target][3]} ({x2}, {y2})")
        return int(min(x1, x2) + (abs(x2 - x1) / 2)), int(min(y1, y2) + (abs(y2 - y1) / 2))
    elif dict[target][1] == "from":
        x, y = findLocation(dict, dict[target][2])
        print(f"{int(dict[target][0].split(",")[0])}, {int(dict[target][0].split(",")[1])} from {x}, {y}")
        return x + int(dict[target][0].split(",")[0]), y + int(dict[target][0].split(",")[1])
    else:
        print(f"at {int(dict[target][1].split(",")[0])}, {int(dict[target][1].split(",")[1])}")
        return int(dict[target][1].split(",")[0]), int(dict[target][1].split(",")[1])

def fromChainBFS(instructions, start, target):
    queue = [([start], (0, 0))]
    print(f"connecting {start} to {target}")
    
    while queue:
        chain, (dx, dy) = queue[0]
        print(chain)
        queue = queue[1:]
        for instruction in instructions:
            if chain[len(chain) - 1] in instruction and instruction[0] == FROM:
                #print(f"FOUND ONE: {instruction}\n")
                if target == instruction[3]: 
                    return (dx + instruction[2][0], dy + instruction[2][1])
                elif target == instruction[0]:
                    return (dx - instruction[2][0], dy - instruction[2][1])
                elif chain[len(chain) - 1] == instruction[1] and instruction[3] not in chain: 
                    queue.append((chain + [instruction[3]], (dx + instruction[2][0], dy + instruction[2][1])))
                elif chain[len(chain) - 1] == instruction[3] and instruction[1] not in chain:
                    queue.append((chain + [instruction[1]], (dx - instruction[2][0], dy - instruction[2][1])))
            elif chain[len(chain) - 1] in instruction and instruction[0] == BETWEEN:
                if chain[len(chain) - 1] == instruction[2] and instruction[1] not in chain and type(instruction[1]) == type("string") and instruction[3] not in chain and type(instruction[3]) == type("string"):
                    # 2 from 1 = 1 from 3
                    dist2 = fromChainBFS(instructions, instruction[1], instruction[3])
                    if dist2 != None:
                        queue.append((chain + [instruction[1]], (dx + dist2[0], dy + dist2[1])))
    

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    known = {}
    instructions = []
    for line in data:
        splitLine = line.split(" ")
        if splitLine[2] == "at":
            known[splitLine[0]] = (int(splitLine[3].split(",")[0]), int(splitLine[3].split(",")[1]))
        elif splitLine[2] == "between":
            instructions.append([BETWEEN, splitLine[0], splitLine[3], splitLine[5]])
        elif splitLine[3] == "from":
            instructions.append([FROM, splitLine[0], (int(splitLine[2].split(",")[0]), int(splitLine[2].split(",")[1])), splitLine[4]])
    
    done = False
    while (not done):
        print(len(instructions))
        for instruction in instructions:
            for i in range(len(instruction)):
                if instruction[i] in known.keys():
                    instruction[i] = known[instruction[i]]

        newInstructions = []
        done = True
        for instruction in instructions:
            if instruction[0] == BETWEEN and type(instruction[2]) == type((0, 0)) and type(instruction[3]) == type((0, 0)):
                done = False
                x1, y1 = instruction[2]
                x2, y2 = instruction[3]
                known[instruction[1]] = (min(x1, x2) + (abs(x2 - x1) // 2), min(y1, y2) + (abs(y2 - y1) // 2))
            elif instruction[0] == BETWEEN and type(instruction[1]) == type((0, 0)) and type(instruction[2]) == type((0, 0)):
                done = False
                x1, y1 = instruction[1]
                x2, y2 = instruction[2]
                known[instruction[3]] = (x2 + (2 * (x1 - x2)), y2 + (2 * (y1 - y2)))
            elif instruction[0] == BETWEEN and type(instruction[1]) == type((0, 0)) and type(instruction[3]) == type((0, 0)):
                done = False
                x1, y1 = instruction[1]
                x2, y2 = instruction[3]
                known[instruction[2]] = (x2 + (2 * (x1 - x2)), y2 + (2 * (y1 - y2)))
            elif instruction[0] == BETWEEN and type(instruction[1]) == type((0, 0)):
                print(instruction, fromChainBFS(instructions, instruction[2], instruction[3]))
                newInstructions.append(instruction)
            elif instruction[0] == BETWEEN and type(instruction[2]) == type((0, 0)):
                print(instruction, fromChainBFS(instructions, instruction[1], instruction[3]))
                newInstructions.append(instruction)
            elif instruction[0] == BETWEEN and type(instruction[3]) == type((0, 0)):
                print(instruction, fromChainBFS(instructions, instruction[1], instruction[2]))
                newInstructions.append(instruction)
            elif instruction[0] == FROM and type(instruction[1]) == type((0, 0)):
                done = False
                known[instruction[3]] = (instruction[1][0] - instruction[2][0], instruction[1][1] - instruction[2][1])
            elif instruction[0] == FROM and type(instruction[3]) == type((0, 0)):
                done = False
                known[instruction[1]] = (instruction[3][0] + instruction[2][0], instruction[3][1] + instruction[2][1])
            else:
                newInstructions.append(instruction)
        
        instructions = newInstructions
        
    
if __name__ == "__main__":
    main()