def blum_blum_shub(x0, p, q, cant_generar):
    m = p * q
    xi = x0
    print(f"\n--- ALGORITMO BLUM BLUM SHUB (m={m}) ---")
    print(f"{'i':<5} | {'Fórmula':<25} | {'Xi+1':<10} | {'ri = Xi+1/(m-1)':<15}")
    print("-" * 65)
    
    for i in range(cant_generar):
        # Fórmula: (xi^2) mod m
        cuadrado = xi**2
        resultado = cuadrado % m
        
        ri = resultado / (m - 1)
        
        formula_txt = f"({xi}^2) mod {m}"
        print(f"{i+1:<5} | {formula_txt:<25} | {resultado:<10} | {ri:<15.4f}")
        xi = resultado

# Ejemplo de tu imagen: p=199, q=151, x0=317
blum_blum_shub(317, 199, 151, 7)