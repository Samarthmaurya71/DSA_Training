def count_valleys(steps, path):
    level = 0
    valleys = 0
    for step in path:
        if step == 'U':
            level += 1
            if level == 0:
                valleys += 1
        else:
            level -= 1
    return valleys

n = int(input("Enter no. : "))
path = input("Enter Sequence : ").strip()
print(count_valleys(n, path))
