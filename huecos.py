import math
from scipy.stats import chi2

def prueba_huecos(lista_nums, lim_inf, lim_sup, alpha_signif):
    # 1. Generar la secuencia binaria S
    s = []
    for x in lista_nums:
        if lim_inf <= x <= lim_sup:
            s.append(1)
        else:
            s.append(0)
    
    print(f"\nSecuencia S (1 si está en [{lim_inf}, {lim_sup}], 0 si no):")
    print(s)

    # 2. Contar el tamaño de los huecos entre 1s
    huecos = []
    contador = 0
    primer_uno = False
    
    for bit in s:
        if bit == 1:
            if primer_uno:
                huecos.append(contador)
            primer_uno = True
            contador = 0
        else:
            contador += 1
            
    h = len(huecos) # Total de huecos
    print(f"Tamaños de los huecos encontrados: {huecos}")
    print(f"Total de huecos (h): {h}")

    # 3. Conteo de frecuencias observadas (Oi)
    oi = [0] * 6
    for tam in huecos:
        if tam >= 5:
            oi[5] += 1
        else:
            oi[tam] += 1

    # 4. Cálculo de tabla y estadístico
    theta = lim_sup - lim_inf # beta - alpha
    
    print("\n" + "="*85)
    print(f"{'Tamaño i':<10} | {'Oi':<5} | {'Fórmula Ei':<30} | {'Ei':<10} | {'((Oi-Ei)^2)/Ei':<15}")
    print("-" * 85)

    suma_chi = 0.0
    for i in range(6):
        if i < 5:
            # Ei = h * theta * (1-theta)^i
            ei = h * theta * (math.pow(1 - theta, i))
            formula_txt = f"({h})({theta:.2f})({1-theta:.2f})^{i}"
        else:
            # Ei = h * (1-theta)^5
            ei = h * (math.pow(1 - theta, 5))
            formula_txt = f"{h}({1-theta:.2f})^5"
        
        # Componente Chi-cuadrado
        calculo = ((oi[i] - ei)**2) / max(ei, 1e-9)
        suma_chi += calculo
        
        cat_txt = str(i) if i < 5 else ">= 5"
        print(f"{cat_txt:<10} | {oi[i]:<5} | {formula_txt:<30} | {ei:<10.4f} | {calculo:<15.4f}")

    print("-" * 85)
    print(f"{'TOTAL':<18} h={h:<30} | {'X0^2 =':<10} | {suma_chi:.4f}")
    print("="*85)

    # 5. Valor crítico y conclusión
    v = 5 # Grados de libertad fijos para 6 categorías
    valor_tabla = chi2.ppf(1 - alpha_signif, v)
    
    print(f"\nEstadístico calculado (X0^2): {suma_chi:.4f}")
    print(f"Valor crítico tabla (alpha={alpha_signif:.3f}, v={v}): {valor_tabla:.4f}")

    if suma_chi < valor_tabla:
        print(f"\nComo {suma_chi:.4f} < {valor_tabla:.4f}:")
        print("RESULTADO: No se puede rechazar la hipótesis de independencia.")
    else:
        print(f"\nComo {suma_chi:.4f} > {valor_tabla:.4f}:")
        print("RESULTADO: SE RECHAZA la hipótesis de independencia.")

# --- FLUJO PRINCIPAL (ENTRADA POR TECLADO) ---

n = int(input("Ingrese la cantidad de números aleatorios (n): "))
confianza = float(input("Ingrese el porcentaje de confianza (ej. 95): "))
alpha_signif = (100 - confianza) / 100

print("\nDefina el intervalo (alpha, beta):")
lim_inf = float(input("  Límite inferior (alpha): "))
lim_sup = float(input("  Límite superior (beta): "))

print(f"\nIngrese los {n} números uno por uno:")
lista_ingresada = []
for i in range(n):
    num = float(input(f"  Valor {i+1}: "))
    lista_ingresada.append(num)

# Ejecución de la prueba
prueba_huecos(lista_ingresada, lim_inf, lim_sup, alpha_signif)