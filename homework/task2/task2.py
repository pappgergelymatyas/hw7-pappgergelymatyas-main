def task2():
    pass
# a függvénnyel a két legnagyobb értékű számot kiválasztjuk a listából, összeszorozzuk őket, és megnézzük, hogy mely a nagyobb
def task2(list_of_numbers):
    if len(list_of_numbers) < 2:
        return 0

    # A lista rendezése növekvő sorrendben
    list_of_numbers.sort()

    # A két legnagyobb elem (utolsó két szám a rendezett listában)
    max1 = list_of_numbers[-1]
    max2 = list_of_numbers[-2]

    # A két legkisebb elem (első két szám a rendezett listában)
    min1 = list_of_numbers[0]
    min2 = list_of_numbers[1]

    egyik = max1 * max2
    masik = min1 * min2
    eredmeny = max(egyik, masik)

    return eredmeny
