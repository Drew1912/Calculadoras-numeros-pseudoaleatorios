# from collections import Counter
# from scipy.stats import chi2

# def clasificar_poker(lista_numeros):
#     clasificaciones = []
    
#     for num in lista_numeros:
#         # 1. Extraemos solo la parte decimal (después del punto)
#         # Convertimos a string y tomamos lo que está después del '.'
#         decimales = str(num).split('.')[1]
        
#         # 2. Contamos cuántas veces aparece cada dígito
#         # Ejemplo: '12233' -> { '2': 2, '3': 2, '1': 1 }
#         conteo = Counter(decimales)
        
#         # 3. Obtenemos las frecuencias y las ordenamos de mayor a menor
#         # Ejemplo: [2, 2, 1]
#         frecuencias = sorted(conteo.values(), reverse=True)
        
#         # 4. Clasificamos según el patrón de frecuencias
#         if frecuencias == [1, 1, 1, 1, 1]:
#             categoria = "TD"
#         elif frecuencias == [2, 1, 1, 1]:
#             categoria = "1P"
#         elif frecuencias == [2, 2, 1]:
#             categoria = "2P"
#         elif frecuencias == [3, 1, 1]:
#             categoria = "T"
#         elif frecuencias == [3, 2]:
#             categoria = "TP"
#         elif frecuencias == [4, 1]:
#             categoria = "P"
#         elif frecuencias == [5]:
#             categoria = "Q"
#         else:
#             # En caso de que el número tenga menos de 5 decimales 
#             # o una combinación no estándar
#             categoria = "Otras combinaciones"
            
#         clasificaciones.append(categoria)
        
#     return clasificaciones

# def clasificar_poker_3_decimales(lista_numeros):
#     clasificaciones = []
    
#     for num in lista_numeros:
#         # 1. Extraemos los decimales y aseguramos que sean 3 (rellenando con 0 si es necesario)
#         partes = str(num).split('.')
#         decimales = partes[1] if len(partes) > 1 else ""
#         decimales = decimales.ljust(3, '0')[:3] # Forzamos a 3 dígitos
        
#         # 2. Contamos frecuencias
#         conteo = Counter(decimales)
#         frecuencias = sorted(conteo.values(), reverse=True)
        
#         # 3. Clasificación para 3 dígitos
#         if frecuencias == [1, 1, 1]:
#             categoria = "TD"
#         elif frecuencias == [2, 1]:
#             categoria = "1P"
#         elif frecuencias == [3]:
#             categoria = "T"
#         else:
#             categoria = "Otras combinaciones"
            
#         clasificaciones.append(categoria)
        
#     return clasificaciones

# def clasificar_poker_4_decimales(lista_numeros):
#     clasificaciones = []
    
#     for num in lista_numeros:
#         # 1. Extraemos los decimales y aseguramos que sean 4
#         partes = str(num).split('.')
#         decimales = partes[1] if len(partes) > 1 else ""
#         # Ajustamos el ljust y el slice a 4
#         decimales = decimales.ljust(4, '0')[:4] 
        
#         # 2. Contamos frecuencias (se mantiene igual)
#         conteo = Counter(decimales)
#         frecuencias = sorted(conteo.values(), reverse=True)
        
#         # 3. Clasificación específica para 4 dígitos
#         if frecuencias == [1, 1, 1, 1]:
#             categoria = "TD"  # Todos Diferentes
#         elif frecuencias == [2, 1, 1]:
#             categoria = "1P"  # Un Par
#         elif frecuencias == [2, 2]:
#             categoria = "2P"  # Dos Pares
#         elif frecuencias == [3, 1]:
#             categoria = "T"   # Una Tercia
#         elif frecuencias == [4]:
#             categoria = "P"   # Poker
#         else:
#             categoria = "Otras combinaciones"
            
#         clasificaciones.append(categoria)
        
#     return clasificaciones

# def clasificar_poker_5_decimales(lista_numeros):
#     clasificaciones = []
    
#     for num in lista_numeros:
#         # 1. Extraemos los decimales y aseguramos que sean exactamente 5
#         partes = str(num).split('.')
#         decimales = partes[1] if len(partes) > 1 else ""
#         # Ajustamos el ljust y el slice a 5 para el estándar de la prueba
#         decimales = decimales.ljust(5, '0')[:5] 
        
#         # 2. Contamos frecuencias de cada dígito
#         conteo = Counter(decimales)
#         frecuencias = sorted(conteo.values(), reverse=True)
        
#         # 3. Clasificación específica para 5 dígitos (Prueba de Poker Estándar)
#         if frecuencias == [1, 1, 1, 1, 1]:
#             categoria = "TD"  # Todos Diferentes
#         elif frecuencias == [2, 1, 1, 1]:
#             categoria = "1P"  # Un Par
#         elif frecuencias == [2, 2, 1]:
#             categoria = "2P"  # Dos Pares
#         elif frecuencias == [3, 1, 1]:
#             categoria = "T"   # Una Tercia
#         elif frecuencias == [3, 2]:
#             categoria = "TP"  # Full (Tercia y Par)
#         elif frecuencias == [4, 1]:
#             categoria = "P"   # Poker
#         elif frecuencias == [5]:
#             categoria = "Q"   # Quintilla
#         else:
#             categoria = "Otras combinaciones"
            
#         clasificaciones.append(categoria)
        
#     return clasificaciones


# def tres_decim():
#     tabla_3_decim= {
#         "TD":0.72 , 
#         "T":0.01 ,
#         "1P":0.27
#     }
    
# def cuatro_decim():
#     tabla_4_decim = {
#         "TD":0.5040,
#         "1P":0.4320,
#         "2P":0.0270,
#         "T":0.0360,
#         "P":0.0010
#     }
    
# def cinco_decim():
#     tabla_5_decim = {
#         "TD":0.3024,
#         "1P":0.5040,
#         "2P":0.1080,
#         "TP":0.0090,
#         "T":0.0720,
#         "P":0.0045,
#         "Q":0.0001
#     }
    
# def obtener_conteo_poker(clasificaciones):
#     # Usamos Counter para contar las repeticiones en la lista
#     conteo = Counter(clasificaciones)
    
#     # Creamos un diccionario con las abreviaturas que pediste
#     # .get(llave, 0) asegura que si una categoría no aparece, devuelva 0 en lugar de error
#     resumen = {
#         "TD": conteo.get("TD", 0),
#         "1P": conteo.get("1P", 0),
#         "2P":  conteo.get("2P", 0),
#         "TP": conteo.get("TP",0),
#         "T": conteo.get("T",0),
#         "P": conteo.get("P",0),
#         "Q":conteo.get("Q",0)
        
        
#     }
#     return resumen
    
# n = int(input("cantidad de numeros aleatorios (n): "))
# lista = []
# for i in range(n):
#     numero = float(input(f"ingrese el valor {i+1}: "))
#     lista.append(numero)
    
# resultados_de_tabla = clasificar_poker_5_decimales(lista)
# print(resultados_de_tabla)

# resultado_clasificacion_frecuencias = obtener_conteo_poker(resultados_de_tabla)


# # 3. Imprimes de forma elegante
# print("\n" + "="*30)
# print(f"{'Categoría':<15} | {'Cantidad (Oi)':<10}")
# print("-" * 30)
# for cat, total in resultado_clasificacion_frecuencias.items():
#     print(f"{cat:<15} | {total:<10}")
# print("="*30)

# frecuencias_dinamicas = [v for v in resultado_clasificacion_frecuencias.values() if v > 0]

# print("\nFrecuencias activas (solo las que tienen puntos):")
# print(frecuencias_dinamicas)

from collections import Counter
from scipy.stats import chi2

def clasificar_poker(lista_numeros):
    clasificaciones = []
    
    for num in lista_numeros:
        # 1. Extraemos solo la parte decimal (después del punto)
        # Convertimos a string y tomamos lo que está después del '.'
        decimales = str(num).split('.')[1]
        
        # 2. Contamos cuántas veces aparece cada dígito
        # Ejemplo: '12233' -> { '2': 2, '3': 2, '1': 1 }
        conteo = Counter(decimales)
        
        # 3. Obtenemos las frecuencias y las ordenamos de mayor a menor
        # Ejemplo: [2, 2, 1]
        frecuencias = sorted(conteo.values(), reverse=True)
        
        # 4. Clasificamos según el patrón de frecuencias
        if frecuencias == [1, 1, 1, 1, 1]:
            categoria = "TD"
        elif frecuencias == [2, 1, 1, 1]:
            categoria = "1P"
        elif frecuencias == [2, 2, 1]:
            categoria = "2P"
        elif frecuencias == [3, 1, 1]:
            categoria = "T"
        elif frecuencias == [3, 2]:
            categoria = "TP"
        elif frecuencias == [4, 1]:
            categoria = "P"
        elif frecuencias == [5]:
            categoria = "Q"
        else:
            # En caso de que el número tenga menos de 5 decimales 
            # o una combinación no estándar
            categoria = "Otras combinaciones"
            
        clasificaciones.append(categoria)
        
    return clasificaciones

def clasificar_poker_3_decimales(lista_numeros):
    clasificaciones = []
    
    for num in lista_numeros:
        # 1. Extraemos los decimales y aseguramos que sean 3 (rellenando con 0 si es necesario)
        partes = str(num).split('.')
        decimales = partes[1] if len(partes) > 1 else ""
        decimales = decimales.ljust(3, '0')[:3] # Forzamos a 3 dígitos
        
        # 2. Contamos frecuencias
        conteo = Counter(decimales)
        frecuencias = sorted(conteo.values(), reverse=True)
        
        # 3. Clasificación para 3 dígitos
        if frecuencias == [1, 1, 1]:
            categoria = "TD"
        elif frecuencias == [2, 1]:
            categoria = "1P"
        elif frecuencias == [3]:
            categoria = "T"
        else:
            categoria = "Otras combinaciones"
            
        clasificaciones.append(categoria)
        
    return clasificaciones

def clasificar_poker_4_decimales(lista_numeros):
    clasificaciones = []
    
    for num in lista_numeros:
        # 1. Extraemos los decimales y aseguramos que sean 4
        partes = str(num).split('.')
        decimales = partes[1] if len(partes) > 1 else ""
        # Ajustamos el ljust y el slice a 4
        decimales = decimales.ljust(4, '0')[:4] 
        
        # 2. Contamos frecuencias (se mantiene igual)
        conteo = Counter(decimales)
        frecuencias = sorted(conteo.values(), reverse=True)
        
        # 3. Clasificación específica para 4 dígitos
        if frecuencias == [1, 1, 1, 1]:
            categoria = "TD"  # Todos Diferentes
        elif frecuencias == [2, 1, 1]:
            categoria = "1P"  # Un Par
        elif frecuencias == [2, 2]:
            categoria = "2P"  # Dos Pares
        elif frecuencias == [3, 1]:
            categoria = "T"   # Una Tercia
        elif frecuencias == [4]:
            categoria = "P"   # Poker
        else:
            categoria = "Otras combinaciones"
            
        clasificaciones.append(categoria)
        
    return clasificaciones

def clasificar_poker_5_decimales(lista_numeros):
    clasificaciones = []
    
    for num in lista_numeros:
        # 1. Extraemos los decimales y aseguramos que sean exactamente 5
        partes = str(num).split('.')
        decimales = partes[1] if len(partes) > 1 else ""
        # Ajustamos el ljust y el slice a 5 para el estándar de la prueba
        decimales = decimales.ljust(5, '0')[:5] 
        
        # 2. Contamos frecuencias de cada dígito
        conteo = Counter(decimales)
        frecuencias = sorted(conteo.values(), reverse=True)
        
        # 3. Clasificación específica para 5 dígitos (Prueba de Poker Estándar)
        if frecuencias == [1, 1, 1, 1, 1]:
            categoria = "TD"  # Todos Diferentes
        elif frecuencias == [2, 1, 1, 1]:
            categoria = "1P"  # Un Par
        elif frecuencias == [2, 2, 1]:
            categoria = "2P"  # Dos Pares
        elif frecuencias == [3, 1, 1]:
            categoria = "T"   # Una Tercia
        elif frecuencias == [3, 2]:
            categoria = "TP"  # Full (Tercia y Par)
        elif frecuencias == [4, 1]:
            categoria = "P"   # Poker
        elif frecuencias == [5]:
            categoria = "Q"   # Quintilla
        else:
            categoria = "Otras combinaciones"
            
        clasificaciones.append(categoria)
        
    return clasificaciones


def tres_decim():
    tabla_3_decim= {
        "TD":0.72 , 
        "T":0.01 ,
        "1P":0.27
    }
    
def cuatro_decim():
    tabla_4_decim = {
        "TD":0.5040,
        "1P":0.4320,
        "2P":0.0270,
        "T":0.0360,
        "P":0.0010
    }
    
def cinco_decim():
    tabla_5_decim = {
        "TD":0.3024,
        "1P":0.5040,
        "2P":0.1080,
        "TP":0.0090,
        "T":0.0720,
        "P":0.0045,
        "Q":0.0001
    }
    
def obtener_conteo_poker(clasificaciones):
    # Usamos Counter para contar las repeticiones en la lista
    conteo = Counter(clasificaciones)
    
    # Creamos un diccionario con las abreviaturas que pediste
    # .get(llave, 0) asegura que si una categoría no aparece, devuelva 0 en lugar de error
    resumen = {
        "TD": conteo.get("TD", 0),
        "1P": conteo.get("1P", 0),
        "2P":  conteo.get("2P", 0),
        "TP": conteo.get("TP",0),
        "T": conteo.get("T",0),
        "P": conteo.get("P",0),
        "Q":conteo.get("Q",0)
    }
    return resumen
    
n = int(input("cantidad de numeros aleatorios (n): "))
lista = []
for i in range(n):
    numero = float(input(f"ingrese el valor {i+1}: "))
    lista.append(numero)
    
resultados_de_tabla = clasificar_poker_5_decimales(lista)
print(resultados_de_tabla)

resultado_clasificacion_frecuencias = obtener_conteo_poker(resultados_de_tabla)


# 3. Imprimes de forma elegante
print("\n" + "="*30)
print(f"{'Categoría':<15} | {'Cantidad (Oi)':<10}")
print("-" * 30)
for cat, total in resultado_clasificacion_frecuencias.items():
    print(f"{cat:<15} | {total:<10}")
print("="*30)

frecuencias_dinamicas = [v for v in resultado_clasificacion_frecuencias.values() if v > 0]

print("\nFrecuencias activas (solo las que tienen puntos):")
print(frecuencias_dinamicas)

# ==========================================
# AGREGANDO EL BLOQUE DE CÁLCULO ESTADÍSTICO
# ==========================================

# 1. Definimos las probabilidades (P_i) que pide la prueba para 5 decimales
probabilidades_poker = {
    "TD": 0.3024,
    "1P": 0.5040,
    "2P": 0.1080,
    "TP": 0.0090,
    "T":  0.0720,
    "P":  0.0045,
    "Q":  0.0001
}

print("\n" + "="*85)
print(f"{'Categoría':<25} | {'Pi':<8} | {'Oi':<5} | {'Ei (n*Pi)':<10} | {'((Oi-Ei)^2)/Ei':<15}")
print("-" * 85)

suma_chi0 = 0.0

# 2. Calculamos cada fila de la tabla basándonos en tus resultados previos
for cat, pi in probabilidades_poker.items():
    oi = resultado_clasificacion_frecuencias.get(cat, 0) # Obtenemos tu conteo Oi
    ei = n * pi                                         # Calculamos Ei
    
    # Aplicamos la fórmula: ((Oi - Ei)^2) / Ei
    # Usamos max(ei, 1e-9) por seguridad matemática contra divisiones por cero
    componente_chi = ((oi - ei)**2) / max(ei, 1e-9)
    suma_chi0 += componente_chi
    
    print(f"{cat:<25} | {pi:<8.4f} | {oi:<5} | {ei:<10.4f} | {componente_chi:<15.5f}")

print("-" * 85)
print(f"{'TOTAL':<42} | n={n:<5} | X0^2 = {suma_chi0:.4f}")
print("="*85)

# 3. Valor de la tabla de Chi-cuadrada (v = 6 grados de libertad)
alpha = 0.05 
v = 6 
valor_tabla = chi2.ppf(1 - alpha, v)

print(f"\nEstadístico Calculado (X0^2): {suma_chi0:.4f}")
print(f"Valor de Tabla (X^2_{alpha},{v}): {valor_tabla:.4f}") # Debería dar 12.5916

# 4. Conclusión final siguiendo la lógica de tus capturas
if suma_chi0 < valor_tabla:
    print(f"\nComo {suma_chi0:.4f} < {valor_tabla:.4f}")
    print(">>> No se puede rechazar la hipótesis de independencia (Los números son aleatorios).")
else:
    print(f"\nComo {suma_chi0:.4f} > {valor_tabla:.4f}")
    print(">>> SE RECHAZA la hipótesis de independencia (Los números NO son aleatorios).")