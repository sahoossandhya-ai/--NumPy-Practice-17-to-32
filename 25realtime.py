import numpy as np 

#Initialize attendence values for 5 students
attendence=np.ones(5,dtype=int)

#Display initial values
print("Initial Attendance:",attendence)

#Calculate the total initialized attendence count
print("Total:",np.sum(attendence))