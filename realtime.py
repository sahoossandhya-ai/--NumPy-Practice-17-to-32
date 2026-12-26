#Student marks management
'''
Suppose we have three students and their marks in three subjects
Student    python     Numpy    Pandas
_________________________________________
Student1   90          95       75
Student2   85          75       92
Student3   95          88       85
'''
import numpy as np

#Store the marks of three students
marks=np.array([
    [90,95,75],
    [85,75,92],
    [95,88,85]
])

#Display all Student marks
print("Student Marks:")
print(marks)

#calculate the total marks
print("Total Marks:",np.sum(marks))

#calculate the average marks 
print("Total marks:",np.mean(marks))

#Display the array dimensions
print("Dimensions:",marks.ndim)

#Display the array share
print("Shape:",marks.shape)