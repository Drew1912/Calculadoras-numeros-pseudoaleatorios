def congruencial_cuadratico(x0, m, a, b, c, cant_generar):
    xi = x0
    print("\n--- ALGORITMO CONGRUENCIAL CUADRÁTICO ---")
    print(f"{'i':<5} | {'Fórmula':<35} | {'Xi+1':<10} | {'ri = Xi+1/(m-1)':<15}")
    print("-" * 75)
    
    for i in range(cant_generar):
        # Fórmula de la imagen
        termino_cuadratico = a * (xi**2)
        termino_lineal = b * xi
        suma = termino_cuadratico + termino_lineal + c
        resultado = suma % m
        
        ri = resultado / (m - 1)
        
        formula_txt = f"({a}*{xi}^2 + {b}*{xi} + {c}) mod {m}"
        print(f"{i+1:<5} | {formula_txt:<35} | {resultado:<10} | {ri:<15.4f}")
        xi = resultado

# Ejemplo de tu imagen: X0=13, m=8, a=26, b=27, c=27
congruencial_cuadratico(13, 8, 26, 27, 27, 8)