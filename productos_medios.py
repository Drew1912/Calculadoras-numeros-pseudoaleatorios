def generar(x0,x1,iteraciones):
    d1,d2 = x0,x1
    
    for i in range(iteraciones):
        x0x1 = d1*d2
        x_n_1 = extraer_numeros(x0x1)
        r_i = x_n_1/10000
        print(f"Iteracion: {i+1}, Xa= {d1}, Xb= {d2}, XaXb = {x0x1}, Xn = {x_n_1}, ri = {r_i:.4f}")
        d1 = d2
        d2 = x_n_1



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
    
    

generar(5015,5734,5)