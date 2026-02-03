n = int(input("How many rows do you want?"))

count = 0

for i in range(n):
    for j in range(i+1):
        print(count, end=" ")
        count += 1
    print()