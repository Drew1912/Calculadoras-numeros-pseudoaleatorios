def congruencial_multiplicativo(x0, a, m, cant_generar):
    xi = x0
    print("\n--- ALGORITMO CONGRUENCIAL MULTIPLICATIVO ---")
    print(f"{'i':<5} | {'Fórmula (a * Xi) mod m':<25} | {'Xi+1':<10} | {'ri = Xi+1/(m-1)':<15}")
    print("-" * 75)
    
    for i in range(cant_generar):
        # Aplicamos la fórmula directa
        multiplicacion = a * xi
        resultado = multiplicacion % m
        
        ri = resultado / (m - 1)
        
        formula_txt = f"({a} * {xi}) mod {m}"
        print(f"{i+1:<5} | {formula_txt:<25} | {resultado:<10} | {ri:<15.4f}")
        xi = resultado

# Ejemplo: X0=17, a=5, m=32
congruencial_multiplicativo(17, 5, 32, 7)