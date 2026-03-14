def congruencial_aditivo(secuencia, m, cant_generar):
    # 'secuencia' es la lista inicial [X1, X2, ... Xn]
    X = secuencia.copy()
    n = len(secuencia)
    
    print("\n--- ALGORITMO CONGRUENCIAL ADITIVO ---")
    print(f"{'i':<5} | {'Fórmula':<25} | {'Xi':<10} | {'ri = Xi/(m-1)':<15}")
    print("-" * 65)
    
    for i in range(n, n + cant_generar):
        # Tomamos el anterior (i-1) y el primero de la secuencia actual (i-n)
        suma = X[i-1] + X[i-n]
        resultado = suma % m
        X.append(resultado)
        
        ri = resultado / (m - 1)
        
        formula_txt = f"({X[i-1]} + {X[i-n]}) mod {m}"
        print(f"{i-n+1:<5} | {formula_txt:<25} | {resultado:<10} | {ri:<15.4f}")

# Ejemplo de tu imagen: 65, 89, 98, 03, 69; m=100
congruencial_aditivo([65, 89, 98, 3, 69], 100, 7)