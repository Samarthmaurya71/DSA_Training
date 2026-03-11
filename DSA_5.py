n = int(input("Enter number of dealerships: "))

for i in range(1, n+1):
    cars,bikes = map(int,input(f"Enter cars and bikes in dealership {i}: ").split())
    tyres = (cars * 4) + (bikes * 2)
    print(tyres)
    print(f"dealership{i} contains {cars} cars and {bikes} bikes")
    print(f"Total number of tyres in dealership{i} is ({cars} x 4) + ({bikes} x 2) = {tyres}")

print("There are total", n, "dealerships")
