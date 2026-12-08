## Slide 1

Algoritmer

| Definition:  En algoritm är en stegvis metod av väldefinierade exekverbara (körbara) instruktioner avsedda att utföra en uppgift eller lösa ett problem.  |
|----|

![](../.img/10-algoritmer/algoritmer-bildspel-1.png "Google Shape;56;p13")

## Slide 2

![](../.img/10-algoritmer/algoritmer-bildspel-2.png "Google Shape;61;p14")

average(array)

    sum = 0     i = 0

    while i \< array.length          sum = sum +array\[i\]          i = i +1

    avg = summa / array.length     return avg

Exempel 1.1

Nedan beskrivs en algoritm för att beräkna medelvärdet av talen i en array.

Pseudokod								Flödesschema

## Slide 3

Linjär sökning

| linearSearch(value, array)     i = 0     while i \< array.length         if array\[i\] == value             return i         i = i + 1     return -1 |
|----|

Pseudokod för linjär sökning

## Slide 4

Binär  sökning

![](../.img/10-algoritmer/algoritmer-bildspel-3.png "Google Shape;76;p16")

Talen i listan är  sorterad

## Slide 5

Binär sökning

Binär sökning, med stegvisa instruktioner

vp = 0, hp = array.length - 1

mp = (hp + vp) / 2

Om sökt  värde = array\[mp\]  så returnera  mp .

Om  mp = vp = hp  avsluta och returnera  -1 .

Om  värde \> array\[mp\]   så sätt  vp = mp + 1  annars  hp = mp - 1 .

Gå till  punkt 2 .
