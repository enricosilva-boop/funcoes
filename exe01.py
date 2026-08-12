def escada(degraus):
    for x in range(1, degraus + 1):
        for y in range(1, x+ 1):
            print(x , '', end = "")
        print()

escada(10000000000)