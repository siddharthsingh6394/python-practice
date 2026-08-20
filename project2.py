# Employee Salary Analysis :-
import numpy as np 
import pandas as pd

salary = np.array([
    [25000, 2, 80],
    [45000, 5, 90],     
    [30000, 3, 75],     
    [60000, 8, 95],     
    [35000, 4, 85] 
]) 

#  average salary of all employee :-
print(np.mean(salary[:,0]))
# highest salary :- 
print(np.max(salary[:,0]))
#  lowest salary :- 
print(np.min(salary[:,0]))
#  average experience of all employee :-
print(np.mean(salary[:,1]))
#  salary greater than 40000 :- 
salar = salary[:,0] 
print(np.where(salar > 40000))
#  performance score is greater than 80 :- 
score = salary[:,2]
print(np.where(score > 80))
#  highest performanace score :- 
hscore = np.max(salary[:,2])
print(np.where(salary[:,2] == hscore))
# standard deviation  of salaries :- 
print(np.std(salary[:,0])) 
# classify employees as High Salary or Low Salary using np.where()
print(np.where(salar > 40000 ,"Highest Salary" ,"Lowest salary"))
# convert the results into a Pandas DataFrame?
result = pd.DataFrame(salary, columns=['Experience','Performance Score'])
print(result)