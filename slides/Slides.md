---
title: Algoritmus Hatékonyság Mérése, Tervezési Paradigmák
marp: true
math: mathjax
class: lead
paginate: false
footer: Prog1 - Prelogika
size: 16:9
theme: uncover
author: Bence Kovács
---

# Algoritmus Hatékonyság Mérése, Tervezési Paradigmák

---

## Algoritmus Hatékonyság Mérése

---

### Miért fontos az algoritmusok hatékonysága?

- Az algoritmusok futási ideje és memóriahasználata közvetlenül befolyásolja egy alkalmazás teljesítményét.
- A nagy adathalmazok vagy komplex problémák megoldásánál az algoritmus hatékonysága kulcsfontosságú.
- Egy hatékony algoritmus gyorsabb és kevesebb erőforrást igényel.

---

### Időkomplexitás

- Az algoritmus futási ideje a bemeneti adathalmaz méretének függvényében.
- Célunk az algoritmus "legrosszabb eset" futási idejének meghatározása.

---

#### Példa

Képzeljük el, hogy van egy nem rendezett listánk számokkal, és ki akarjuk választani belőle a legnagyobb számot. Az algoritmus időkomplexitása lineáris, mivel minden elemet meg kell vizsgálnunk a listában.

---

### Memóriakomplexitás

- Az algoritmus által igényelt memória mennyisége.
- Olyan programok esetében fontos, amelyek nagy adathalmazokat kezelnek vagy sok változót használnak.

---

### Big O Notáció: A Bonyolultság Mértéke

- A Big O notáció az algoritmusok **aszimptotikus komplexitását** írja le, ami megmutatja, hogyan nő a futási idő a bemenet méretével.
- Nem a pontos futási időt adja meg, hanem azt, hogy az algoritmus futási ideje hogyan skálázódik a bemeneti méret növekedésével.

---

#### Példák a Big O Notációra

- **O(1)**: Konstans idő — pl. egy adott listaelem elérése.
- **O(n)**: Lineáris idő — pl. egy lista összes elemének megvizsgálása.
- **O(log n)**: Logaritmikus idő — pl. bináris keresés egy rendezett listában.
- **O(n^2)**: Kvadratikus idő — pl. buborékrendezés, ahol minden elemet összehasonlítunk az összes többivel.

---

### Miért Big O?

- A Big O jelölést a matematikus Edmund Landau fejlesztette ki, és a programozásban is gyorsan elterjedt.
- Az "O" a függvények **növekedési rendjét** (order) jelöli.
- A számítástechnikában az algoritmusok gyorsaságát és skálázhatóságát határozza meg.

---

### Hogyan Számítjuk a Big O-t?

1. **Becsüljük meg az összes alapműveletet** (hozzárendelés, összeadás, memóriakezelés).
2. **Összegezzük** őket.
3. **Távolítsuk el a konstansokat**.
4. **Tartsuk meg csak a legnagyobb rendű elemet**.

---

#### Példa

```python
def find_max(nums):
    max_num = nums[0]  # O(1)
    for num in nums:    # O(n)
        if num > max_num:  # O(1)
            max_num = num  # O(1)
    return max_num       # O(1)

```

---

### Miért így számítjuk a Big O-t?

- **Egyszerűsítés és fókuszálás\***: A Big O notáció segítségével elhagyhatjuk a részleteket, mint például a konstansokat és az alacsonyabb rendű tagokat, amelyek kisebb mértékben befolyásolják a teljesítményt nagy adathalmazok esetén.

- **Általánosítás**: A Big O notáció független a hardveres és szoftveres környezettől, így az algoritmus komplexitását egy adott programozási nyelvtől vagy futtatási környezettől függetlenül tudjuk elemezni.

---

### Miért így számítjuk a Big O-t?

- **Skálázhatóság megértése**: Felmérhetjük, hogy egy algoritmus hogyan viselkedik, amikor a bemenet mérete nagyon nagyra nő. Ez alapvető fontosságú nagyobb rendszerek és alkalmazások tervezésénél, ahol nagy adathalmazokkal dolgoznak.

- **Legrosszabb eset forgatókönyv**: A legtöbb esetben a Big O notáció a legrosszabb esetet jelöli, vagyis azt az idő- és helyigényt, amelyre egy algoritmus a legrosszabb bemenet mellett számíthat.

---

![bigo_function](./img/bigo_functions.png)

---

![inside](./img/image-asset-3-QF70oG.svg)

---

#### 1. O()?

```python
def get_first_element(lst):
    return lst[0]

```

---

#### 2. O()?

```python

def print_all_elements(lst):
    for element in lst:
        print(element)

```

---

#### 3. O()?

```python

def print_all_pairs(text):
    for i in text:
        for j in text:
            print(i, j)

```

---

### Többféle Aszimptotikus Notáció

- Big O (O()): A felső határ meghatározása — hogyan nő a legrosszabb eset.
- Omega (Ω()): Az alsó határ — minimum idő.
- Theta (Θ()): Az időtartomány — pontos növekedési ráta.
- Kis o (o()): Felső határ, a pontos határt nem elérve.

---

## Algoritmus Tervezési Paradigmák

- Az algoritmus tervezési paradigmák különböző megközelítések, amelyek segítenek az algoritmusok hatékony megoldásában.

---

### Három nagyon gyakori tervezési paradigma:

- **Greedy algoritmusok**: Lokálisan optimális döntéseket hoznak remélve, hogy elérik a globális optimumot.
- **Divide and Conquer (Oszd meg és uralkodj)**: A problémát kisebb részekre bontja, megoldja azokat, majd kombinálja az eredményeket.
- **Dynamic Programming**: Az előző lépések eredményeit felhasználva oldja meg az alproblémákat.

---

### Greedy Algoritmusok

- A Greedy algoritmus minden lépésben a legjobb (legoptimálisabb) helyi megoldást választja.
- Célja, hogy ezen részmegoldások összessége globális optimumhoz vezessen.
- Greedy algoritmusokat gyakran használunk olyan problémáknál, ahol a részoptimalizálás teljes optimalizáláshoz vezet.

---

### Greedy Algoritmus Példa: Listarendezés

```python
def selection_sort(arr):
    """Greedy alapú rendezési algoritmus."""
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
```

---

![selection sort](./img/selection_sort.jpg)

---

### Selection sort O(n^2)

- Az algoritmus két egymásba ágyazott ciklussal működik:
  - Az első ciklus $O(n)$ iterációt hajt végre, mivel végigmegy a listán.
  - A második ciklus minden iterációnál egyre kevesebb, de $O(n)$ műveletet végez.
  - Ezért az időkomplexitás $O(n) * O(n) = O(n^2)$.

---

### Divide and Conquer

- A Divide and Conquer megközelítés nagy problémákat kisebb, könnyebben megoldható részekre bont.
- A kisebb problémákat rekurzívan oldja meg, majd az eredményeket egyesíti a végső megoldás érdekében.
- Hatékony nagy adatstruktúrák kezelésénél, például rendezésnél és keresésnél.

---

#### Merge Sort

- A Merge Sort algoritmus John von Neumann nevéhez fűződik, aki az 1940-es években fejlesztette ki.
- Ez az egyik első dokumentált Divide and Conquer alapú algoritmus.
- A Merge Sort egy stabil, hatékony rendezési algoritmus, amely ideális nagy adathalmazok kezelésére.

---

![merge sort](./img/merge_sort_1.png)

---

![merge sort](./img/merge_sort_2.png)

---

### Merge Sort $O(n * log(n))$

- **Felbontás**: Az eredeti listát folyamatosan kettéosztjuk, amíg egyetlen elemek maradnak. Ez a művelet $O(log_2(n))$ időt igényel.
- **Összeolvasztás**: Az egyes részek összeillesztése lineáris időben történik, azaz $O(n)$.
- **Teljes időkomplexitás**: Az algoritmus teljes időigénye $O(n*log_2(n))$.

---

### Dynamic Programming

- A Dinamikus Programozás (DP) olyan technika, amely az alproblémák megoldását tárolja és újrafelhasználja, így elkerülve a többszörös számítást.
- Általában olyan problémákhoz használjuk, amelyekben a részproblémák átfednek, és a megoldásokat újra felhasználhatjuk.

---

#### Dynamic Programming Példa

```python
def fibonacci(n, memo={}):
    """Dinamikus programozás alapú Fibonacci-számítás."""
    if n in memo:
        return memo[n]
    if n <= 2:
        return 1
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]

```

---

### Big O Értéke: O(n)

Az algoritmus összesen $O(n)$ időt igényel, mivel minden egyes Fibonacci-érték csak egyszer kerül kiszámításra és tárolásra.

---

### Miért használjunk Dinamikus Programozást?

- DP jelentősen javítja az algoritmus hatékonyságát, különösen a rekurzív problémáknál.
- Például a Fibonacci-sorozat kiszámítása iteratív megoldással $O(n)$ időkomplexitással valósítható meg a memoizáció segítségével, ami sokkal hatékonyabb, mint az $O(2^n)$ időkomplexitású egyszerű rekurzív megoldás.
