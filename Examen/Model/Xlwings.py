import  pandas as pd

def calcular_Qo( Qmax, Pr, Pwf):
    Qo= Qmax(1-0,2*(Pwf/Pr)-0,8*(Pwf/Pr)**2)
    return Qo


import matplotlib.pyplot as plt

# Datos del problema
Pr = 2400
Qmax = 250
Pwf_list = [2400, 2000, 1500, 1000, 500, 0]

# Calcular Qo para cada Pwf
Qo_list = [calcular_Qo(Pwf, Pr, Qmax) for Pwf in Pwf_list]

# Gráfica
plt.figure()
plt.plot(Pwf_list, Qo_list, marker='o')
plt.xlabel("Pwf (psi)")
plt.ylabel("Qo (stb/d)")
plt.title("Pwf vs Qo para yacimiento saturado")
plt.grid(True)
plt.show()
