def spiral_traverse(matrix):
    result = []
    while matrix:
        result += matrix[0] 
        matrix = matrix[1:]          
        if not matrix:
            break
        matrix = list(zip(*matrix))[::-1]  
    return result

rows, cols = 5, 4
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10,11,12],
    [13,14,15,16],
    [17,18,19,20]]

result = spiral_traverse(matrix)
print(" ".join(map(str, result)))
