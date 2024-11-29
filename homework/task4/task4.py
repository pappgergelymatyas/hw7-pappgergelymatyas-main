def task4(lista, betu):
    eredmeny = lista[0]
    kisbetus_lista = [s.lower() for s in lista]
    betu = betu.lower()
    
    for i in range(1, len(lista)):
        elozo_elofordulas = kisbetus_lista[i-1].count(betu)
        aktualis_elofordulas = kisbetus_lista[i].count(betu)
        
        if aktualis_elofordulas > elozo_elofordulas:
            eredmeny = lista[i]
    
    return betu, eredmeny
pass