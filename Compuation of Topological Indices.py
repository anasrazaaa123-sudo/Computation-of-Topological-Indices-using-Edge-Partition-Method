# Python algorithm to compute topological indices by inserting Edge partion

import numpy as np

m = 7

P = np.array([10,9,8,9,7,6,6])
Q = np.array([11,10,9,9,8,7,6])
R = np.array([4,4,5,1,4,3,1])

G1  = np.zeros(m)
G2  = np.zeros(m)
G3  = np.zeros(m)
G4  = np.zeros(m)
G5  = np.zeros(m)
G6  = np.zeros(m)
G7  = np.zeros(m)
G8  = np.zeros(m)
G9  = np.zeros(m)
G10 = np.zeros(m)
G11 = np.zeros(m)
G12 = np.zeros(m)
G13 = np.zeros(m)
G14 = np.zeros(m)
G15 = np.zeros(m)
for n in range(m):
    G1[n]  = R[n] * (P[n] + Q[n])
    G2[n]  = R[n] * (2 / (P[n] + Q[n]))
    G3[n]  = R[n] * (P[n] * Q[n])
    G4[n]  = R[n] * (P[n]**2 + Q[n]**2)
    G5[n]  = R[n] * (np.sqrt((P[n] + Q[n]) / (P[n] * Q[n])))
    G6[n]  = R[n] * (np.sqrt((P[n] * Q[n]) / (P[n] + Q[n])))
    G8[n]  = R[n] * ((P[n] * Q[n]) / (P[n] + Q[n]))
    G10[n] = R[n] * (P[n] * Q[n] * (P[n] + Q[n]))
    G12[n]  = R[n] * (P[n] + Q[n])**2
    G13[n]  = R[n] * (1/(np.sqrt(P[n] + Q[n])))
    G14[n]  = R[n] * (2*(np.sqrt((P[n] + Q[n]) / (P[n] * Q[n]))))
    G15[n]  = R[n] * (1/(np.sqrt(P[n] * Q[n])))
# Summation
G1  = np.sum(G1)
G2  = np.sum(G2)
G3  = np.sum(G3)
G4  = np.sum(G4)
G5  = np.sum(G5)
G6  = np.sum(G6)
G8  = np.sum(G8)
G10 = np.sum(G10)
G11 = np.sum(G11)
G12 = np.sum(G12)
G13 = np.sum(G13)
G14 = np.sum(G14)
G15 = np.sum(G15)

# Output
print("G1 =", G1)
print("G2 =", G2)
print("G3 =", G3)
print("G4 =", G4)
print("G5 =", G5)
print("G6 =", G6)
print("G8 =", G8)
print("G10 =", G10)
print("G12 =", G12)
print("G13 =", G13)
print("G14 =", G14)
print("G15 =", G15)

