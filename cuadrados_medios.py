def generar(x,iteraciones):
    x_n = x 
    for i in range (iteraciones):
        cuadrado = x_n**2
        extraido = extraer_numeros(cuadrado)
        r_i = extraido / 10000
        print(f"Iteracion: {i+1}, Xn = {extraido}, Ri = {r_i:.4f}")
        x_n = extraido
    return "Se completaron las iteraciones "


def extraer_numeros(n):
    cad_n = str(n)
    tamanho = len(cad_n)
    if tamanho % 2 == 0:
        i = (tamanho//2) - 2
        fin = i + 4
        return int(cad_n[i:fin])
        
    else:
        cad_n = cad_n.zfill(tamanho + 1) #aumenta ceros a la izquierda para que el numero sea de digito par y devuelva los numeros correctamente
        tamanho = len(cad_n)
        i = (tamanho//2) - 2
        fin = i + 4
        return int(cad_n[i:fin])


iteraciones = int(input("que cantidad de iteraciones va a generar ?: "))
print(generar(7543,iteraciones))