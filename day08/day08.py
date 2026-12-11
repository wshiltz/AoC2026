def main():
    with open("input.txt", "r") as file:
        data = [line.strip().split(": ")[1] for line in file.readlines()]
        
    seed = data[0]
    start = int(data[1]) - 1 + 100000000000000
    length = int(data[2])

    sequence = seed

    i = 0
    while(len(sequence) <= start + length):

        #print(sequence[i:i+i+1][::-1])
        #print(f"{len(sequence)} / {start+length}")
        addition = sequence[i:i+i+1][::-1]
        #print(f"Adding {len(addition)} chars")
        sequence += addition

        if i < 10:
            print(sequence[i+1], sequence[len(sequence)-1-1])

        i += 1

        

    print(sequence[start:start+length])
        

    
if __name__ == "__main__":
    main()