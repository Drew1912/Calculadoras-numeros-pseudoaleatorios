def generar(a,c,m,x0,iteraciones):
    x = x0
    lista_un = []
    for i in range(iteraciones):
        axn = a*x
        axnc = axn + c
        x_n_1 = axnc % m
        u_n = x_n_1 / m
        print(f"iteracion: {i+1}, X_0= {x}, a*x_n= {axn}, a*x_n+c= {axnc}, x_n+1= {x_n_1}, u_n= {u_n}")
        x = x_n_1
        lista_un.append(u_n)
    
    print(lista_un)
    num_a_verficar = lista_un[0]
    try:
        print(f"el elemento {num_a_verficar} se repite en la iteracion {lista_un.index(num_a_verficar,1)+1}")
    except ValueError:
        print("el numero no se repitio en estas iteraciones")
        
        
generar(9,13,32,8,33)