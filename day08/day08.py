def main():
    with open("input.txt", "r") as file:
        data = [line.strip().split(": ")[1] for line in file.readlines()]
        
    seed = data[0]
    start = int(data[1]) - 1 + 100000000000000
    length = int(data[2])

    sequence = seed

    answer = ""
        
    a = 0
    b = len(seed)
    while(b <= start):
        a += 1
        b += a
    
    a -= 1
    b -= 1 
    diff = b - start

    i = 0
    while(len(sequence) <= a+diff+1):
        sequence += sequence[i:i+i+1][::-1]
        i += 1

    answer = sequence[a+diff-length+1:a+diff+1][::-1]
        

    print(answer)
        

    
if __name__ == "__main__":
    main()