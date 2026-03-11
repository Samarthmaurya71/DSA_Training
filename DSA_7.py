def find_factors(n):
    if n == 0:
        return "No Factors"
    n = abs(n)  
    factors = []
    for i in range(1, n+1):
        if n % i == 0:
            factors.append(i)
    return factors

num = int(input("Enter a number: "))
result = find_factors(num)

if result == "No Factors":
    print(result)
else:
    print(",".join(map(str, result)))
