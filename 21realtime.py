#Real-time employee bonus management

import numpy as np 

#Create bonus values for 5 employees
bonus=np.zeros(5,dtype=int)

#Assign bonus amounts to employees
bonus[0]=3000
bonus[1]=6000
bonus[2]=5000
bonus[3]=4000
bonus[4]=7000

#Display employee bonus details
print("Employee Bonuses:",bonus)

#Calculate total bonus expenditure
print("Total Bonus:",np.sum(bonus))

#Calculate average bonus 
print("Average Bonus:",np.mean(bonus))

