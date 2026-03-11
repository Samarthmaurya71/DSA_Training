def pythagorean_triplets(limit):
    t=[]
    for a in range(1,limit):
        for b in range(a,limit):
            c=(a**2+b**2)**0.5
            if c.is_integer() and c <= limit:
                t.append((a,b,int(c)))
    return t

print(pythagorean_triplets(20))
