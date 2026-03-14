def generar(a,x,iteraciones):

    x_variable = x
    
    
    for i in range (iteraciones):
        
        ax = a*x_variable
        x_n_1 = extraer_numeros(ax)
        r_i = x_n_1/10000
        
        print(f"Iteracion: {i+1}, a= {a}, X= {x_variable}, ax = {ax}, Xn = {x_n_1}, ri = {r_i:.4f}")
        x_variable = x_n_1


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
    
    

generar(6965,9803,5)