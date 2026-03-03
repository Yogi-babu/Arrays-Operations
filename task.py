#task-1
import numpy as np
np.random.seed(42)
sco=np.random.randint(50,101,size=(5,4))
third_student=sco[2,1]
last_stu=sco[3:5, :]
first_student=sco[0:3,1:3]
print("Scores:\n",sco)
print("Third student score in second subject:",third_student)
print("Scores of last two students:\n",last_stu)
print("Scores of first three students in second and third subjects:\n",first_student)
#task-2
col_mean=np.round(sco.mean(axis=0),2)
print("Mean score for Column:",col_mean)
cur=np.array([5,3,7,2])
cur_sco=sco+cur
cur_sco=np.clip(cur_sco,None,100)
print("Current scores after adding cur:\n",cur_sco)
row_max=cur_sco.max(axis=1)
print("Maximum score for row-wise:",row_max)
#task-3
row_min=cur_sco.min(axis=1)
row_max=cur_sco.max(axis=1)
normal=(cur_sco-row_min)/(row_max-row_min)
print("Normalized scores:\n",normal)
max_index=np.unravel_index(np.argmax(cur_sco),cur_sco.shape)
print("Index of maximum score:",max_index)
above_90=cur_sco[cur_sco>90]
print("Scores above 90:",above_90)