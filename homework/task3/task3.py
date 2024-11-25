def task3(input_list):
    # a függvénnyel összeadjuk az egyedi, a pozitív és negatív számokat miután már eltávolítottuk a többször megjelenő számokat
    egyedi_szamok = list(set(input_list))

    pozitiv_szamok = []

    for num in egyedi_szamok:
        if num > 0:
            pozitiv_szamok.append(num)

    paratlan_szamok = []

    for num in pozitiv_szamok:
        if num % 2 != 0: 
            paratlan_szamok.append(num)
    return sum(paratlan_szamok)
