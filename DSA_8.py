def rotate_matrix(matrix):

    rotated = list(zip(*matrix[::-1]))
  
    return [list(row) for row in rotated]

# Input
matrix = [[1,2,3],[4,5,6],[7,8,9]]

# Output
result = rotate_matrix(matrix)
print("Rotated Matrix:", result)
