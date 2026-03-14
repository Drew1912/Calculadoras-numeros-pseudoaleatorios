import math
from scipy.stats import chi2,norm

def sumatoria_numeros(iteraciones):
    lista = []
    for i in range (iteraciones):
        
        elemento_i = float(input(f"ingrese el valor {i+1} : "))
        lista.append(elemento_i)
    
    print(lista)
    return sum(lista)/iteraciones

def calculo_z0(x,iter):
    z = ((0.5-x)*math.sqrt(iter))/0.2887
    
    return z
    
def calculo_de_z_alpha(alpha):
    alpha_decimal = float(alpha) / 100
    z_alpha_2 = norm.ppf(1 - (alpha_decimal / 2))
    return z_alpha_2

iteraciones = int(input("ingrese la cantidad de numeros"))
alpha = input("ingrese el numero alpha: ")
calculo = sumatoria_numeros(iteraciones)
print(calculo)
print(calculo_z0(calculo,iteraciones))  

z_critico = calculo_de_z_alpha(alpha)
print(z_critico)