import numpy as np

R1 = np.random.randint(1,11,10)
print(R1)

#$lices

print(R1[0:5])
print(R1[2:7])
print(R1[2:])
print(R1[::2])
print(R1[::-1])

#Selectec index

print(R1[[3,6,8]])

#Conditional slicing

print(R1[R1 %2 == 0])
print(R1[R1 > 5])