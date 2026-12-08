### Uppgift 1

Skriv ett program som läser in två flyttal och skriver ut summan av talen.

### Uppgift 2

Skriv ett program som läser in längden i meter på en person. Om längden på personen överstiger 2 m skall “Basketspelare” skrivas ut, annars “Handbollsspelare”.

Se till att ta hand om fel som kan uppstå vid inmatning med try-catch-satsen.

### Uppgift 3

Deklarera två variablerna som int. De två inlästa talen skall sedan divideras med varandra.

Se till att programmet tar hand om en nolldivision och talar om detta för användaren. Använd try-catch-satsen!

### Uppgift 4

Skapa ett program som läser in en ålder. Om åldern ligger mellan 35 och 50 år skall “Medelålder” skrivas ut, annars skall “Du är inte i medelåldern” skrivas ut.

### Uppgift 5

Skriv ett program som skriver ut talen 0 till och med 5 med hjälp av

a\) while-satsen

b\) do-while-satsen

c\) for-satsen

d\) for-satsen i steg om 0.5

### Uppgift 6

Skriv ett program som skriver ut talen 0, 3, 6, 9, 12, … , 30 med hjälp av en for-sats.

### Uppgift 7

Fullfölj programmet nedan så att det skriver ut innehållet i arrayen

1)  i ordning efter positionerna, arra\[0\], array\[1\] o.s.v.

2)  i omvänd ordning, d.v.s. sista talet först.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> ReverseArray {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] array = {1, 3, 7, 9, 11};</p>
<p><strong>for</strong>(<strong>int</strong> i = ... ; ....; ...){</p>
<p>System.<em><strong>out</strong></em>.print(array[i] + " ");</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Uppgift 8

Gör om programmet i uppgift 7 och använd ArrayList istället för den primitiva arrayen.

### Uppgift 9

Skapa en metod som summerar två tal och returnerar summan. Metodhuvudet skall se ut som nedan.

|                                                                      |
|----------------------------------------------------------------------|
| **public** **static** **double** sum(**double** nr1, **double** nr2) |

### Uppgift 10

Skapa en metod som heter ***fahrenheitToCelsius***. Metoden skall ta emot temperaturen i fahrenheit och returnera temperaturen i °C.

För att omvandla kan du använda formeln

$`c = \frac{(F - 32)}{1.8}`$

### Uppgift 11

Skriv en metod med parametrarna name, ssn (personnummer) och phone. Alla är av typen String. Metoden skall skriva ut information om personen som i rutan nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Namn: Jenny Bylund</p>
<p>Personnummer: 19921102-1212</p>
<p>Telefon: 0451 34 43 34</p></td>
</tr>
</tbody>
</table>

### Uppgift 12

Skriv en metod som tar emot två heltal som parametrar. Metoden skall returnera det minsta av talen. Döp metoden till ***min***.

### Uppgift 13

Skapa en metod som returnerar medelvärdet av talen i en ArrayList. Metodhuvudet skall se ut som nedan.

|                                                                     |
|---------------------------------------------------------------------|
| **public static** **double** average(ArrayList\<Double\> arrayList) |

Se även till att testa metoden.

### Uppgift 14\* (gör om tid finns)

Gör ett program som läser in ISBN och titlar till böcker i en hashmap. Använd ISBN som nyckel (String).

Inläsningen sker på valfritt sätt, kan ske direkt i koden om så önskas vilket är enklast.

Därefter skall programmet fråga efter ett ISBN. Bokens titel skall då skrivas ut med det inmatade ISBN.
