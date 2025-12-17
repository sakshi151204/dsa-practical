A = [[1, 2], [3, 4],[1,2]]
B = [[5, 6], [7, 8],[1,2]]
C = [[0, 0], [0, 0],[0,0]]

for i in range(3):
    for j in range(2):
        C[i][j] = A[i][j] + B[i][j]

print(C)
