from sympy import *
from sympy.polys.matrices import DomainMatrix

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    vars = {}
    instructions = []
    for line in data:
        splitLine = line.split(" ")
        if splitLine[2] == "at":
            vars[f"{splitLine[0]}_x"], vars[f"{splitLine[0]}_y"] = symbols(f"{splitLine[0]}_x {splitLine[0]}_y")
            
            instructions.append(Eq(vars[f"{splitLine[0]}_x"], int(splitLine[3].split(",")[0])))
            instructions.append(Eq(vars[f"{splitLine[0]}_y"], int(splitLine[3].split(",")[1])))
        elif splitLine[2] == "between":
            vars[f"{splitLine[0]}_x"], vars[f"{splitLine[0]}_y"] = symbols(f"{splitLine[0]}_x {splitLine[0]}_y")
            vars[f"{splitLine[3]}_x"], vars[f"{splitLine[3]}_y"] = symbols(f"{splitLine[3]}_x {splitLine[3]}_y")
            vars[f"{splitLine[5]}_x"], vars[f"{splitLine[5]}_y"] = symbols(f"{splitLine[5]}_x {splitLine[5]}_y")
            
            instructions.append(Eq(vars[f"{splitLine[0]}_x"] - vars[f"{splitLine[3]}_x"], vars[f"{splitLine[5]}_x"] - vars[f"{splitLine[0]}_x"]))
            instructions.append(Eq(vars[f"{splitLine[0]}_y"] - vars[f"{splitLine[3]}_y"], vars[f"{splitLine[5]}_y"] - vars[f"{splitLine[0]}_y"]))
        elif splitLine[3] == "from":
            vars[f"{splitLine[0]}_x"], vars[f"{splitLine[0]}_y"] = symbols(f"{splitLine[0]}_x {splitLine[0]}_y")
            vars[f"{splitLine[4]}_x"], vars[f"{splitLine[4]}_y"] = symbols(f"{splitLine[4]}_x {splitLine[4]}_y")
            
            instructions.append(Eq(vars[f"{splitLine[4]}_x"] + int(splitLine[2].split(",")[0]), vars[f"{splitLine[0]}_x"]))
            instructions.append(Eq(vars[f"{splitLine[4]}_y"] + int(splitLine[2].split(",")[1]), vars[f"{splitLine[0]}_y"]))

    locations = solve(instructions, tuple(vars.keys()))
    print(locations)
    
if __name__ == "__main__":
    main()