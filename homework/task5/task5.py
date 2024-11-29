def task5(eredeti_lista):
    uj_lista = []
    
    for elem in eredeti_lista:
        uj_lista.append(str(elem))
    
    for i in range(len(uj_lista) - 1):
        if uj_lista[i] > uj_lista[i + 1]:
            eredeti_lista.remove(eredeti_lista[i])
    
    szam = 0
    
    for elem in eredeti_lista:
        if elem > szam:
            szam = elem
    
    return szam
