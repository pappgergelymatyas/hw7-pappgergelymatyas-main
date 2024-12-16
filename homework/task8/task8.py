def task8(input_lista, masodik_param):
    ures_lista = []
    
    for elem in input_lista:
        valtozo = elem / masodik_param
        if valtozo % 2 == 0:
            ures_lista.append(elem)
    
    if ures_lista:
        return max(ures_lista) * masodik_param
    else:
        return 0
pass
#