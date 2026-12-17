PART2 = True

visited = set()

def reverseSearch(data, acc):
    if data == []:
        return [acc]
    else:
        results = []
        
        line = data[0].split(" ")[2:]
        # print(len(data))
        
        if line[1] == '+':
            nextAcc = acc - int(line[2])
        elif line[1] == '-':
            nextAcc = int(line[0]) - acc
            
        if (len(line) > 3) and (line[5] == '>'):
            if not (acc > int(line[6])) and (len(data), acc) not in visited:
                results += reverseSearch(data[1:], acc)
                visited.add((len(data), acc))
            if (nextAcc > int(line[6])) and (len(data), nextAcc) not in visited:
                results += reverseSearch(data[1:], nextAcc)
                visited.add((len(data), nextAcc))
        elif (len(line) > 3) and (line[5] == '<'):
            if not (acc < int(line[6])) and (len(data), acc) not in visited:
                results += reverseSearch(data[1:], acc)
                visited.add((len(data), acc))
            if (nextAcc < int(line[6])) and (len(data), nextAcc) not in visited:
                results += reverseSearch(data[1:], nextAcc)
                visited.add((len(data), nextAcc))
        elif (len(data), nextAcc) not in visited:
            results += reverseSearch(data[1:], nextAcc)
            visited.add((len(data), nextAcc))
            
        if len(data) > 100:
            print(line, len(data))
        return set(results)
            

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    acc = 2026
    if not PART2:
        for line in data:
            line = line.split(" ")[2:]
            if (len(line) == 3) or (line[5] == '>' and acc > int(line[6])) or (line[5] == '<' and acc < int(line[6])):
                if line[1] == '+':
                    acc += int(line[2])
                elif line[1] == '-':
                    acc = int(line[0]) - acc
                    
        print(acc)
    else:
        data.reverse()
        results = reverseSearch(data, acc)
        print(len(results))
        
        
    
if __name__ == "__main__":
    main()