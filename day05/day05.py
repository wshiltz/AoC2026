import sys

def pressButtons(num, presses, combos, digits, mults, divs, transforms):
    nexts = []
    if (presses == 0):
        return combos
    for digit in digits:
        if num != 0:
            next = int(str(num) + str(digit))
        else:
            next = digit
        if (next not in combos) and (len(str(next)) < 5):
            combos.add(next)
            nexts.append(next)
    for mult in mults:
        next = num * mult
        if (next not in combos) and (len(str(next)) < 5):
            combos.add(next)
            nexts.append(next)
    for div in divs:
        next = num // div
        if (next not in combos) and (len(str(next)) < 5):
            combos.add(next)
            nexts.append(next)
    for transform in transforms:
        next = ""
        for i in range(0, len(str(num))):
            if int(transform[0]) == int(str(num)[i]):
                next += str(transform[1])
            else: 
                next += str(num)[i]
        if (int(next) not in combos) and (len(next) < 5):
            combos.add(int(next))
            nexts.append(int(next))
    next = int(str(oct(num))[2:])
    if (next not in combos) and (len(str(next)) < 5):
        combos.add(next)
        nexts.append(int(next))
    if len(str(num)) > 1:
        next = int(str(num)[:-1])
        if (next not in combos) and (len(str(next)) < 5):
            combos.add(next)
            nexts.append(int(next))
    
    for next in nexts:
        combos = combos.union(pressButtons(next, presses-1, combos, digits, mults, divs, transforms))
    
    return combos
    

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    data = data[0]
        
    digits = []
    mults = []
    divs = []
    transforms = []
    
    for i in range(0, len(data)-2):
        if data[i] == "[":
            if data[i+1].isdigit() and data[i+2] == "]":
                digits.append(int(data[i+1]))
            elif data[i+1] == "*":
                mults.append(int(data[i+2]))
            elif data[i+1] == "/":
                divs.append(int(data[i+2]))
            elif data[i+2] == "-" and i + 4 < len(data):
                transforms.append((int(data[i+1]), int(data[i+4])))
    
    combos = set([0])
    presses = 9999
    sys.setrecursionlimit(10000)
    combos = pressButtons(0, presses, combos, digits, mults, divs, transforms)
    sys.setrecursionlimit(1000)
    print(sum(combos))
            
    
if __name__ == "__main__":
    main()