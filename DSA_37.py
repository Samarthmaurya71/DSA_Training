def can_shift(s, goal):
    if len(s) != len(goal):
        return False
    return goal in (s + s)

s = input("Enter first string: ")
goal = input("Enter second string: ")
print(can_shift(s, goal))
