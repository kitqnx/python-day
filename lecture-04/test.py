colume = int(input('The number: '))
for i in range (1,1000000):
    print(f"{i:3}", end=" ")
    if i % colume == 0:
        print()
        