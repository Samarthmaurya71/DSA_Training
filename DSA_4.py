def solve_equation(a, b):
    result =(a*a*a) + (a*a*b) + (2*a*a*b) + (2*a*b*b) + (a*b*b) + (b*b*b)
    return result

a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

print("Result of equation:", solve_equation(a, b))
