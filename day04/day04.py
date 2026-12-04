PART = 2

def compare(list1, list2):
    for i in range(0, len(list1)):
        if (list1[i] != list2[i]) and (list2[i] != "?"):
            return False
    return True

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
        
    if PART == 2:
        temp = ""
        for line in data:
            temp += line
        data = [temp]
        
    totalInstructions = 0
    for line in data:
        instructions = [line[0]]
        barcode = list(line)
        searching = True
        while searching:
            extendedBarcode = barcode
            if (len(barcode) % len(instructions) != 0):
                for i in range(0, (len(instructions) - (len(barcode) % len(instructions)))):
                    extendedBarcode.append("?")
            
            searching = False
            for i in range(0, len(extendedBarcode), len(instructions)):
                if not compare(instructions, extendedBarcode[i:i+len(instructions)]):
                    for j in range(0, len(instructions)):
                        if instructions[j] == "?":
                            instructions[j] = extendedBarcode[i+j]
                        if compare(instructions, extendedBarcode[i:i+len(instructions)]):
                            break
                    if not compare(instructions, extendedBarcode[i:i+len(instructions)]):
                        searching = True
                        instructions = extendedBarcode[0:len(instructions)+1]
                        break
        totalInstructions += len(instructions)
    print(totalInstructions)
                
            
        
    
if __name__ == "__main__":
    main()