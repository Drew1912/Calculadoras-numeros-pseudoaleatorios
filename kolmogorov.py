import math

def ordenar_numeros(lista):
    lista.sort()
    return lista

def determinar_fi(n):
    for i in range (n):
        print(f"--{i+1}/{n}")
        
def calcular_estadistico(n, lista):
    diferencias = []
    for i in range (1, n+1):
        f_i = i/n
        r_i = lista[i -1]
        
        diff = abs(f_i - r_i)
        diferencias.append(diff)
        
    dn = max(diferencias)
    return dn

def obtener_critico(n, alpha):
    tabla_5x100to = {
        1: 0.975, 2: 0.842, 3: 0.708, 4: 0.624, 5: 0.565,
        10: 0.410, 15: 0.338, 20: 0.294, 25: 0.270, 30: 0.240, 35: 0.230
    }
    
    if n in tabla_5x100to:
        return tabla_5x100to[n]
    elif n > 35:
        return 1.36 / math.sqrt(n)
    else:
        return 1.36 / math.sqrt(n)
    



alpha = int(input("ingrese el valor de alpha: "))
alpha = alpha/100

n = int(input("cantidad de numeros aleatorios (n): "))
lista = []
for i in range(n):
    numero = float(input(f"ingrese el valor {i+1}: "))
    lista.append(numero)
    
print("PASO 2: ORDENAR LOS NUMEROS PSEUDOALEATORIOS")
print(f"--lista sin ordenar: {lista}")

print(f"--5lista ordenada: {ordenar_numeros(lista)}")

print("PASO 3 Determinar F^i; de acuerdo a la siguiente relación : F^i = i/n")
determinar_fi(n)

print("PASO 4 CALCULAR EL ESTADISTICO")

resultado_estadistico = calcular_estadistico(n , lista)
print(f"--estadisctico calculado: {resultado_estadistico:.4f}")

d_tabla = obtener_critico(n,alpha)
print(f"--valor critico de la tabla para n {n} y alpha {alpha}: {d_tabla} ")


