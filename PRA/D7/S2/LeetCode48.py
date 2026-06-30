class Solution(object):
    def rotate(self, matrix):
        row=len(matrix)
        column=len(matrix)

        for i in range(row):
            for j in range(i+1,column):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        for k in range(row):
            matrix[k].reverse()
            
# Driver code
matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
rotate=(matrix)
for i in matrix:
    print(i)