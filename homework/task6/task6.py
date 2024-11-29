def task6(bemeneti_lista):
    lista = []
    uj_lista = []
    megoldas = ""
    
    for elem in bemeneti_lista:
        uj_lista.append(elem.lower())
    
    for szo in uj_lista:
        for karakter in szo:
            if szo.count(karakter) >= 3:
                lista.append(szo)
                break
    
    for szo in lista:
        if len(szo) > len(megoldas):
            megoldas = szo
    
    return megoldas
