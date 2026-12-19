---
titel: Uppgifter om metoder
kurs: programmering-1
moment: 05-metoder
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, metoder, parametrar, array, javadoc]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om metoder

_Programmering 1 · Moment 5 · Metoder · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](metoder.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

## Teoriuppgifter

1. Vad är en metod?
2. Varför använder man metoder?
3. Vilken datatyp **returnerar** metoderna nedan?
   1. `public static int sum(double[] array)`
   2. `public static void printStars(int nrOfStars)`
4. Vad är skillnaden mellan att skicka en variabel och en array till en metod?
5. Vad kännetecknar en **klassvariabel**?
6. Kan två variabler med samma namn deklareras i samma klass? Motivera.

## Praktiska uppgifter

**När du ska skapa en metod ska du också skriva ett färdigt program som testar metoden.**

**Kommentera och dokumentera en valfri uppgift med Javadoc.**

### Uppgift 1

Klassen `Math` har många metoder för matematiska beräkningar. Skriv ett program, inte en metod, som läser in ett tal av typen `double` och skriver ut kvadratroten ur talet.

Använd en lämplig metod i klassen `Math`. Läs i 📖 [API-dokumentationen för Math](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html).

### Uppgift 2

Skapa en metod som summerar två tal och returnerar summan. Metodhuvudet ska se ut så här:

```java
public static double sum(double nr1, double nr2)
```

### Uppgift 3

Skapa en metod med namnet `fahrenheitToCelsius`. Metoden ska ta emot en temperatur i grader Fahrenheit och returnera temperaturen i grader Celsius.

Använd formeln

$$C = \frac{F - 32}{1{,}8}$$

### Uppgift 4

Skriv en metod med parametrarna `name`, `ssn` (personnummer) och `phone`, alla av typen `String`. Metoden ska skriva ut uppgifterna om personen så här:

```text
Namn: Jeny Bylund
Personnummer: 19921102-XXXX
Telefon: 0451-XX XX XX
```

### Uppgift 5

Skriv en metod som tar emot två heltal och returnerar det minsta av dem. Kalla metoden `min`.

### Uppgift 6

**C-nivå.** Skapa metoden `printRomb(int side)`, som skriver ut en romb av stjärnor.

Anropet `printRomb(3);` ska ge utskriften:

```text
***
 ***
  ***
```

Varje ny rad börjar med ett mellanslag mer än raden ovanför.

Använd metoden `printStars` från [exemplet med stjärnor](metoder.md#exempel-stjärnor).

### Uppgift 7

**C-nivå.**

1. Skriv en metod som tar emot en array med värden av typen `double` och ett heltal med antalet värden i arrayen. Metoden ska returnera det minsta talet i arrayen.
2. Skriv en ny metod som i stället returnerar det största talet i arrayen.

### Uppgift 8

**A-nivå.** *I uppgiften kan du visa kunnande på C- och A-nivå inom begrepp och algoritmer.*

Skriv en metod som tar emot en array med värden av typen `double` och ett heltal med antalet värden i arrayen. Metoden ska returnera variationsbredden, alltså skillnaden mellan det största och det minsta värdet.

Använd metoderna från uppgift 7.

### Uppgift 9

**A-nivå.** ⭐ **Fördjupning.** *I uppgiften kan du visa kunnande på C- och A-nivå inom planering, begrepp och algoritmer samt i hur du skriver, strukturerar, analyserar och dokumenterar kod.*

Problemet kommer tillbaka senare i kursen, i momentet Algoritmer.

Algoritmen nedan sorterar talen i en array:

1. Börja med **position** = 0.
2. Leta upp index för det minsta talet från och med **position** till slutet av arrayen. Kalla indexet **posMin**.
3. Byt plats (swap) på talen med index **position** och **posMin**.
4. Öka **position** med 1.
5. Om **position** < arrayens längd − 1, gå till steg 2. Annars är arrayen sorterad.

Skapa metoden `sortArray`, som sorterar talen i en array. Skapa gärna en hjälpmetod, `swap`, som byter plats på två tal.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
