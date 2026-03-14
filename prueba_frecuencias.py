import matplotlib.pyplot as plt
from scipy.stats import chi2

def contar_frecuencias_observadas(lista_nums, k):
    # Inicializamos el conteo para los k intervalos
    fo = [0] * k
    ancho_intervalo = 1 / k
    
    for num in lista_nums:
        # Calculamos en qué intervalo cae el número
        # min(..., k-1) maneja el caso exacto de 1.0
        indice = min(int(num / ancho_intervalo), k - 1)
        fo[indice] += 1
    return fo

def mostrar_tabla_frecuencias(fo, fe, k):
    print("\n" + "="*70)
    print(f"{'Intervalo':<15} | {'Oi':<8} | {'Ei':<8} | {'((Oi-Ei)^2)/Ei':<15}")
    print("-" * 70)
    
    suma_chi = 0.0
    ancho = 1 / k
    for i in range(k):
        lim_inf = i * ancho
        lim_sup = (i + 1) * ancho
        rango_txt = f"[{lim_inf:.2f} - {lim_sup:.2f})"
        
        oi = fo[i]
        # Cálculo de la fórmula de la imagen
        calculo = ((oi - fe)**2) / fe
        suma_chi += calculo
        
        print(f"{rango_txt:<15} | {oi:<8} | {fe:<8.2f} | {calculo:<15.4f}")
    
    print("-" * 70)
    print(f"{'TOTAL':<28} | Suma Chi^2: {suma_chi:.4f}")
    print("="*70)
    return suma_chi

def graficar_frecuencias(fo, fe, k):
    intervalos = [f"{i/k}-{(i+1)/k}" for i in range(k)]
    plt.figure(figsize=(10, 5))
    
    # Graficamos las observadas (Oi) y la esperada (Ei)
    plt.bar(intervalos, fo, color='darkorange', alpha=0.7, label='Frecuencia Observada (Oi)')
    plt.axhline(y=fe, color='red', linestyle='--', label=f'Frecuencia Esperada (Ei={fe})')
    
    plt.title('Prueba de Frecuencias (Uniformidad)', fontsize=14)
    plt.xlabel('Intervalos')
    plt.ylabel('Cantidad de Números')
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.show()

# --- FLUJO PRINCIPAL ---

n = int(input("Cantidad de números (n): "))
k = int(input("Cantidad de intervalos (k): "))
a = float(input("Valor de alpha (ej. 5 para 5%): "))
alpha_input = a / 100
# 1. Ingreso de datos
lista_numeros = [float(input(f"Valor {i+1}: ")) for i in range(n)]

# 2. Cálculo de Frecuencia Esperada (FE = n/k)
fe = n / k

# 3. Conteo de frecuencias observadas (Oi)
frecuencias_obs = contar_frecuencias_observadas(lista_numeros, k)

# 4. Tabla y estadístico calculado
chi_calculado = mostrar_tabla_frecuencias(frecuencias_obs, fe, k)

# 5. Valor crítico de tabla
v = k - 1 # Grados de libertad
chi_tabla = chi2.ppf(1 - alpha_input, v)

print(f"\nEstadístico calculado (X0^2): {chi_calculado:.4f}")
print(f"Valor crítico de tabla (X_alpha,k-1): {chi_tabla:.4f}")

# 6. Conclusión según lógica de comparación
if chi_calculado < chi_tabla:
    print(f"\nComo {chi_calculado:.4f} < {chi_tabla:.4f}:")
    print("NO SE PUEDE RECHAZAR la hipótesis de distribución uniforme.")
else:
    print(f"\nComo {chi_calculado:.4f} > {chi_tabla:.4f}:")
    print("SE RECHAZA la hipótesis de distribución uniforme.")

graficar_frecuencias(frecuencias_obs, fe, k)