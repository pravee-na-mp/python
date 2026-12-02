lim = int(input("Enter limit: "))

for i in range(1, lim+1):
    for s in range(i, lim+1):
        print("*", end=" ")

    for j in range(1, i+1):
        print("*", end=" ")

    print()

