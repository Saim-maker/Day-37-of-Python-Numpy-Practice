import numpy as np
a = np.array([[1,2],
             [3,4],
             [5,6]])
print(np.transpose(a))

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A * B)
print(A @ B)

import numpy as np
marks = np.array([80, 70, 90])
weights = np.array([0.3, 0.3, 0.4])
print(np.dot(marks, weights))

import numpy as np
features = np.array([
    [2, 3],
    [4, 5],
    [6, 7]
])
weights = np.array([0.5, 1.5])
print(np.shape(features))
print(np.shape(weights))
predictions = features @ weights
print(predictions)

import numpy as np
scores = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 78],
    [55, 65, 75]
])
student1_marks = sum(scores[0])
student2_marks = sum(scores[1])
student3_marks = sum(scores[2])
student4_marks = sum(scores[3])
print(student1_marks, student2_marks, student3_marks, student4_marks)
average1 = np.average(scores[0])
average2 = np.average(scores[1])
average3 = np.average(scores[2])
average4 = np.average(scores[3])
print(average1, average2, average3, average4)
print("Highest makrs : ",np.max(scores))
print("Lowest makrs : ",np.min(scores))
print("Index of Highest Score: ",np.unravel_index(np.argmax(scores), scores.shape))
print("Standard Deviation : ",np.std(scores))
print("Transpose of matrix: ",np.transpose(scores))
matrix = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])
multiplication = scores @ matrix
print("Multiplication: ",multiplication)
print("Shape: ",np.shape(multiplication))