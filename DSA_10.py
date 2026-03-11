n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter elements: ").split()))

for num in sorted(set(arr)):
    print(num, "occurs", arr.count(num), "times")
