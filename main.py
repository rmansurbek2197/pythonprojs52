class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0])

    def __str__(self):
        return '\n'.join([' '.join([str(num) for num in row]) for row in self.matrix])

    def add(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrix sizes do not match")
        result = [[self.matrix[i][j] + other.matrix[i][j] for j in range(self.cols)] for i in range(self.rows)]
        return Matrix(result)

    def subtract(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrix sizes do not match")
        result = [[self.matrix[i][j] - other.matrix[i][j] for j in range(self.cols)] for i in range(self.rows)]
        return Matrix(result)

    def multiply(self, other):
        if self.cols != other.rows:
            raise ValueError("Matrix sizes do not match")
        result = [[sum(a * b for a, b in zip(self.matrix_row, other.matrix_col)) for other.matrix_col in zip(*other.matrix)] for self.matrix_row in self.matrix]
        return Matrix(result)

    def transpose(self):
        result = [[self.matrix[j][i] for j in range(self.rows)] for i in range(self.cols)]
        return Matrix(result)

def main():
    matrix1 = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    matrix2 = Matrix([[9, 8, 7], [6, 5, 4], [3, 2, 1]])
    print("Matrix 1:")
    print(matrix1)
    print("\nMatrix 2:")
    print(matrix2)
    print("\nAddition:")
    print(matrix1.add(matrix2))
    print("\nSubtraction:")
    print(matrix1.subtract(matrix2))
    print("\nMultiplication:")
    print(matrix1.multiply(matrix2))
    print("\nTranspose of Matrix 1:")
    print(matrix1.transpose())

if __name__ == "__main__":
    main()