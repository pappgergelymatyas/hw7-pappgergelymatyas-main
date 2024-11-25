def task1():
    pass
def task1(input_list):
    # üres a lista?
    if not input_list:
        return -1

    a_counts = []
    for item in input_list:
        if isinstance(item, str):
            # az összes betűt kisbetűssé alakítunk és megszámoljuk az adott betűket
            a_counts.append(item.lower().count('a'))
        else:
            a_counts.append(0)  # ahol nem szöveg van 0-t adunk

    # a legnagyobb 'a' betűszám meghatározása, ha a legnagyobb érték 0 (nincs 'a' betű), -1 számol
    max_value = max(a_counts)
    if max_value == 0:
        return -1
        # a legnagyobb érték első előfordulásának indexe
    return a_counts.index(max_value)