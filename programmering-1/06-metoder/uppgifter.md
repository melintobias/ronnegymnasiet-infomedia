# Teoriuppgifter

1.  Vad är en metod?

2.  Varför använder man metoder?

3.  Vilken datatyp **returnerar** metoderna nedan?\
    a\) public static int sum(double\[\] array)\
    b\) public static void printStars(int nrOfStars)

4.  Vad är skillnaden mellan att skicka en variabel och en array till en metod?

5.  Vad kännetecknar en **klassvariabel**?

6.  Kan man deklarera två variabler med samma namn i en klass?\
    Motivera!

# Praktiska uppgifter![](../.img/06-metoder/uppgifter-1.png)

**I de uppgifter det står att du skall skapa en metod, skall du även skapa ett färdigt program som testar metoderna.**

**En valfri uppgift skall kommenteras och dokumenteras.**

### Uppgift 1

Klassen Math har många metoder för matematiska beräkningar. Gör ett program, inte en metod, som läser in en double och sedan skriver ut vad roten ur det inlästa talet blir.

Använd lämplig metod i klassen Math. Läs på [<u>https://docs.oracle.com/javase/8/docs/api/java/lang/Math.html</u>](https://docs.oracle.com/javase/8/docs/api/java/lang/Math.html)

### Uppgift 2

Skapa en metod som summerar två tal och returnerar summan. Metodhuvudet skall se ut som nedan.

|                                                                      |
|:---------------------------------------------------------------------|
| **public** **static** **double** sum(**double** nr1, **double** nr2) |

### Uppgift 3

Skapa en metod som heter ***fahrenheitToCelsius***. Metoden skall ta emot temperaturen i fahrenheit och returnera temperaturen i °C.

För att omvandla kan du använda formeln

$`c = \frac{(F - 32)}{1.8}`$

### Uppgift 4

Skriv en metod med parametrarna name, ssn (personnummer) och phone. Alla är av typen String. Metoden skall skriva ut information om personen som i rutan nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Namn: Jeny Bylund</p>
<p>Personnummer: 19921102-1212</p>
<p>Telefon: 0451 34 43 34</p></td>
</tr>
</tbody>
</table>

### Uppgift 5

Skriv en metod som tar emot två heltal som parametrar. Metoden skall returnera det minsta av talen. Döp metoden till ***min***.

### ↗Uppgift 6

Skapa en metod ***printRomb(int side)***. Metoden skall skriva ut en romb av stjärnor.

Vid anropet

|                 |
|-----------------|
| *printRomb(3);* |

skall utskriften bli

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>***<br />
***<br />
***</td>
</tr>
</tbody>
</table>

Varje ny rad börjar med ett extra mellanslag.

Använd metoden ***printStars*** i [<u>exempel 4.1</u>](https://docs.google.com/document/d/1PhNOAByxqAI1FXpovLaCqIxUuoDM4FlxdEQd2cji50U/edit#bookmark=id.7bcn5rs9yfnt).

### ↗Uppgift 7

1.  Skriv en metod som tar emot en array av datatypen double och en int med antalet värden i arrayen.\
    Metoden skall returnera det minsta talet i arrayen.

2.  Skapa en ny metod som istället returnerar det största värdet i arrayen

### ↑Uppgift 8

*På denna uppgift kan du visa C och A förmåga på "Begrepp och Algoritmer".*

Skriv en metod som tar emot en array av datatypen *double* och en *int* med antalet värden i arrayen.

Metoden skall returnera variationsbredden.

|                                                                |
|----------------------------------------------------------------|
| Variationsbredd = skillnaden mellan störst- och minsta värdet. |

Utnyttja metoderna i uppgift 7.

### ↑Uppgift 9

På denna uppgift kan du visa C och A förmåga på

- Planera

- Begrepp och algoritmer

- Skriva, läsa, strukturera, analysera, dokumentera, kommentera.

Gör endast denna uppgift om du har tid över. Vi kommer behandla detta problem senare i kursen i momentet Algoritmer.

Nedan beskrivs en algoritm för att sortera tal i en array.

1.  Börja med **position** = 0

2.  Leta från **position efter** det minsta talets position, **posMin** i arrayen.

3.  Byt plats (swap) på talen på **position** och **posMin**.

4.  Öka **position** med 1

5.  Om **position \< längden på arrayen-1**, gå till **punkt 2** annars **avsluta.**

Skapa en metod, ***sortArray***, som sorterar värdena i en array. Här är det lämpligt att skapa en hjälpmetod, ***swap***, för att underlätta sorteringen.
