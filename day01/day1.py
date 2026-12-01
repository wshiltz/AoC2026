PART = 1

def main():
    with open("./input.txt", "r") as file:
        data = [line.strip() for line in file.readlines()]
    
    counts = {}
    for item in data:
        try:
            counts[item] += 1
        except KeyError:
            counts[item] = 1
    if PART == 1:
        sortedCounts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3])
    else:
        sortedCounts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=False)[:3])
        
    product = 1
    for key in sortedCounts.keys():
        product *= int(key)
        
    print(product)
    
if __name__ == "__main__":
    main()