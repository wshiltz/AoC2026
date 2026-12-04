import math

PART = 1

def main():
    with open("input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]  
    
    if PART == 1:
        squares = 0
        for i in range(len(data)):
            for j in range(len(data[i])):
                if data[i][j] == "#":
                    for size in range(1, len(data)):
                        if (i+size < len(data)) and (j+size < len(data[i])):
                            if (data[i+size][j] == "#") and (data[i][j+size] == "#") and (data[i+size][j+size] == "#"):
                                squares += 1
                                
        print(squares)
    else:
        points = []           
        for i in range(len(data)):
            for j in range(len(data[i])):
                if data[i][j] == "#":
                    points.append((i, j))
                
        lines = []
        for point1 in points:
            for point2 in points:
                if (point1[0] <= point2[0]) and (point1[1] < point2[1]):
                    lines.append((point1, point2))
        
        squares = set()
        for point1, point2 in lines:
            distance = math.dist(point1, point2)
            slope = (point2[0] - point1[0]) / (point2[1] - point1[1])  
            if (slope != 0):
                slope = -(1/slope)
                point3 = (round(point1[0] - ((slope * distance)/(math.sqrt(1+(slope**2))))), round(point1[1] - ((distance)/(math.sqrt(1+(slope**2))))))
                point4 = (round(point2[0] - ((slope * distance)/(math.sqrt(1+(slope**2))))), round(point2[1] - ((distance)/(math.sqrt(1+(slope**2))))))
            else:
                point3 = (point1[0] - distance, point1[1])
                point4 = (point2[0] - distance, point2[1])
            if (point3 in points) and (point4 in points):
                squares.add(frozenset([point1, point2, point3, point4]))
                            
        print(len(squares))
    
if __name__ == "__main__":
    main()