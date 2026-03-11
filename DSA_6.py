n = int(input("Enter number of items: "))

products = []
for i in range(n):
    name, price, disc = input().split(",")
    price = int(price)
    disc = int(disc)
    discount_value = (price * disc) // 100
    products.append((name, discount_value))


min_disc = min(d[1] for d in products)

for name, disc in products:
    if disc == min_disc:
        print(name)
