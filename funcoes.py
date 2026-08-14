def primos_rec(n_primo, n_atual = 2, lista_primos = []):
    #Excluir N = 1 e N = 0
    if not isinstance(n_primo, int):
        raise TypeError("Favor inserir um valor inteiro.")
    if n_primo < 2:
        raise ValueError("Favor inserir um valor maior ou igual a 2.")
    #Retornar na última chamada, com X = N
    if n_atual > n_primo:
        return lista_primos
    #Checar se X atual é primo, assumindo que todo X é primo exceto o contrário
    e_primo = True
    for i in range(2, int(n_atual**0.5)+1):
        if n_atual % i == 0:
            e_primo = False
            break
    #Adicionar o X atual, se for primo, à lista
    if n_atual >= 2 and e_primo:
        lista_primos.append(n_atual)

    return primos_rec(n_primo, n_atual + 1, lista_primos)


def primos_iter(n_primo):
    lista_primos = []

    #Excluir N = 1 e N = 0
    if not isinstance(n_primo, int):
        raise TypeError("Favor inserir um valor inteiro.")
    if n_primo < 2:
        raise ValueError("Favor inserir um valor maior ou igual a 2.")
    else:
        #Checar cada X de 2 até N, assumindo que todo X é primo exceto o contrário
        for num in range(2,n_primo+1):
            e_primo = True
            for i in range(2, int(num**0.5)+1):
                if num % i == 0:
                    e_primo = False
                    break
            if e_primo:
                lista_primos.append(num)
    return lista_primos


def fib_iter(n_termo):
    #Validar tipo
    if not isinstance(n_termo, int):
        raise TypeError("Favor inserir um valor inteiro.")
    #Validar valor
    if n_termo < 0:
        raise ValueError("Favor inserir um valor maior ou igual a 0.")
    #Iniciar a variável como uma soma, N = 0 não entra na iteração e retorna 0
    valor_termo = 0
    termo_um = termo_dois = 1
    #Iterar N-2 vezes, N = 1 e N = 2 já estão cobertos
    for i in range(n_termo-2):
        if n_termo == 1 or n_termo == 2:
            valor_termo = termo_um
        else:
            #A partir de N = 3 montar o N-ésimo valor de acordo com a função de Fibonacci
            valor_termo = termo_um + termo_dois
            termo_um = termo_dois
            termo_dois = valor_termo
    return valor_termo


def fib_rec(n_termo, termos_calculados={}):
    #Validar tipo
    if not isinstance(n_termo, int):
        raise TypeError("Favor inserir um valor inteiro.")
    #Validar valor
    if n_termo < 0:
        raise ValueError("Favor inserir um valor maior ou igual a 0.")
    #Checar se o n-ésimo termo já foi calculado, evitar recalcular cada termo anterior
    if n_termo in termos_calculados:
        return termos_calculados[n_termo]
    #Retornar N para N = 0 e N = 1, cobrindo os casos base
    elif n_termo <=1:
        return n_termo
    #A partir de N = 2 montar o N-ésimo de acordo com a função de Fibonacci
    termos_calculados[n_termo] = fib_rec(n_termo-1) + fib_rec(n_termo-2)
    return termos_calculados[n_termo]