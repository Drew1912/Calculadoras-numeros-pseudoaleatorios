import matplotlib.pyplot as plt
from scipy.stats import chi2

def creando_pares(lista):
    return list(zip(lista, lista[1:]))

def obtener_frecuencias(pares, k, intervalos):
    matriz = [[0 for _ in range(k)] for _ in range(k)]
    for x, y in pares:
        columna = min(int(x / intervalos), k - 1)
        fila = min(int(y / intervalos), k - 1)
        matriz[fila][columna] += 1
    return matriz

def obtener_secuencia_cuadrantes(matriz, k):
    secuencia = []
    for c in range(k):
        for f in range(k):
            secuencia.append(matriz[f][c])
    return secuencia

def graficar_puntos(pares, intervalos, k, matriz):
    if not pares: return
    coordenadas_x, coordenadas_y = zip(*pares) 
    plt.figure(figsize=(7, 7))
    plt.plot(coordenadas_x, coordenadas_y, marker='o', color='darkorange', label='Pares')
    
    ticks = [i * intervalos for i in range(k + 1)]
    plt.xticks(ticks); plt.yticks(ticks)
    
    for f in range(k):
        for c in range(k):
            txt_x = (c * intervalos) + (intervalos / 2)
            txt_y = (f * intervalos) + (intervalos / 2)
            plt.text(txt_x, txt_y, f"{matriz[f][c]}", ha='center', va='center', fontweight='bold', color='blue')

    plt.title('Pares y Conteo por Cuadrante')
    plt.grid(True, linestyle='--')
    plt.show()
    
def realizar_iteraciones(fo,fe):
    fofe = []
    for i in range (len(fo)):
        formula = ((fo[i]-fe)**2/fe)
        fofe.append(f"{formula:.4f}")
    return fofe

def hacer_suma(lista):
    x_sum = 0.0
    for i in range (len(lista)):
        numero = round ( float(lista[i]), 4 )
        x_sum = x_sum + numero
    return round(x_sum,4)
    
def conseguir_valor_de_tabla(alpha,k,x_x):
    k_tabla = (k**2)-1
    valor_critico = chi2.ppf(1-alpha,k_tabla)
    print(f"--el valor de la tabla de chi^2 en cuanto a valores a= {alpha} y k^2-1 = {k_tabla} es:   {valor_critico}")
    if(x_x < valor_critico):
        print("NO se puede rechazar la hipotesis de que los numeros provienen de una distribucion uniforme")
    else:
        print("se rechaza la hipotesis de que los numeros provienen de una distribucion uniforme")



# --- Flujo Principal ---
n = int(input("cantidad de numeros: "))
k = int(input("valor de k (ej. 4): "))
a = int(input("valor de alpha"))
alpha = a / 100
fe = (n-1)/(k**2)
intervalos = 1/k
lista = [float(input(f"valor {i+1}: ")) for i in range(n)]

lista_pares = creando_pares(lista)
frecuencias = obtener_frecuencias(lista_pares, k, intervalos)

# OBTENER Y MOSTRAR LA SECUENCIA
secuencia_final = obtener_secuencia_cuadrantes(frecuencias, k)

print(f"\nMatriz de frecuencias:")
for fila in reversed(frecuencias): print(fila)

print(f"\nSecuencia (Columna por columna, de abajo a arriba):")
print(secuencia_final)

graficar_puntos(lista_pares, intervalos, k, frecuencias)

lista_formula = realizar_iteraciones(secuencia_final,fe)
print(f"lista de resultado de formula:")
print(lista_formula)

print("suma de todos las iteraciones de la formula: ")
print(hacer_suma(lista_formula))

conseguir_valor_de_tabla(alpha,k,hacer_suma(lista_formula))

