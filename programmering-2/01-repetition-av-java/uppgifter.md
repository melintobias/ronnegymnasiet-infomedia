---
titel: Uppgifter i repetitionen av Java
kurs: programmering-2
moment: 01-repetition-av-java
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, inmatning, undantag, loopar, arrayer, arraylist, metoder, hashmap]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i repetitionen av Java

_Programmering 2 · Moment 1 · Repetition av Java · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Uppgifterna repeterar grunderna från Programmering 1. Läs in värden från tangentbordet med `Scanner` om inget annat anges. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Uppgift 1

Skriv ett program som läser in två flyttal och skriver ut summan av talen.

## Uppgift 2

Skriv ett program som läser in en persons längd i meter. Om längden överstiger 2 m ska ”Basketspelare” skrivas ut. Annars ska ”Handbollsspelare” skrivas ut.

Hantera fel som kan uppstå vid inmatningen med en `try`-`catch`-sats.

## Uppgift 3

Läs in två heltal och lagra dem i variabler av typen `int`. Dividera sedan det första talet med det andra.

Programmet ska hantera division med noll och tala om det för användaren. Använd en `try`-`catch`-sats.[^nolldivision]

## Uppgift 4

Skriv ett program som läser in en ålder. Om åldern är från och med 35 till och med 50 år ska ”Medelålders” skrivas ut. Annars ska ”Du är inte medelålders” skrivas ut.

## Uppgift 5

Skriv ett program som skriver ut talen 0 till och med 5 med hjälp av

1. en `while`-sats,
2. en `do`-`while`-sats,
3. en `for`-sats,
4. en `for`-sats i steg om 0,5.[^flyttal]

## Uppgift 6

Skriv ett program som skriver ut talen 0, 3, 6, 9, 12, …, 30 med hjälp av en `for`-sats.

## Uppgift 7

Gör klart programmet nedan så att det skriver ut innehållet i arrayen

1. i ordning efter positionerna, `array[0]`, `array[1]` och så vidare,
2. i omvänd ordning, det vill säga sista talet först.

Byt ut `...` mot egen kod. Programmet går inte att köra förrän du har gjort det.

```java
public class ReverseArray {
    public static void main(String[] args) {
        int[] array = {1, 3, 7, 9, 11};

        for (int i = ...; ...; ...) {
            System.out.print(array[i] + " ");
        }
    }
}
```

## Uppgift 8

Gör om programmet i uppgift 7 så att det använder en `ArrayList` i stället för en vanlig array.

## Uppgift 9

Skriv en metod som summerar två tal och returnerar summan. Metodhuvudet ska se ut så här:

```java
public static double sum(double nr1, double nr2)
```

## Uppgift 10

Skriv en metod som heter `fahrenheitToCelsius`. Metoden ska ta emot en temperatur i grader Fahrenheit och returnera temperaturen i grader Celsius.

Använd formeln

$$C = \frac{F - 32}{1{,}8}$$

## Uppgift 11

Skriv en metod med parametrarna `name`, `ssn` (personnummer) och `phone`, alla av typen `String`. Metoden ska skriva ut information om personen så här:

```text
Namn: Jenny Bylund
Personnummer: 19921102-1212
Telefon: 0451 34 43 34
```

## Uppgift 12

Skriv en metod som heter `min`. Den ska ta emot två heltal som parametrar och returnera det minsta av dem.

## Uppgift 13

Skriv en metod som returnerar medelvärdet av talen i en `ArrayList`. Metodhuvudet ska se ut så här:[^list]

```java
public static double average(ArrayList<Double> arrayList)
```

Testa metoden.

## Uppgift 14

**C-nivå.** Skriv ett program som lagrar ISBN och titlar på böcker i en `HashMap`. Använd ISBN som nyckel av typen `String`.

Du väljer själv hur böckerna läggs in. Enklast är att lägga in dem direkt i koden.

Programmet ska sedan fråga efter ett ISBN och skriva ut titeln på boken med det ISBN:et.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^nolldivision]: Heltalsdivision med noll kastar `ArithmeticException`. Med `double` kastas inget undantag. Resultatet blir i stället `Infinity`, `-Infinity` eller `NaN` enligt 📖 [Java Language Specification, avsnitt 15.17.2](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.2).

[^flyttal]: Det fungerar att räkna upp en `double` med 0,5, eftersom 0,5 kan lagras exakt i binär form. Med steg som 0,1 blir det avrundningsfel som gör att loopen kan köras en gång för mycket eller för lite. I sådana fall är det säkrare att loopa med ett heltal och räkna ut värdet, till exempel `i / 10.0`.

[^list]: I professionell Java brukar parametern ha gränssnittstypen `List<Double>`, så att metoden fungerar med alla listtyper. Läs mer i 📖 [Javas handledning om gränssnittet List](https://docs.oracle.com/javase/tutorial/collections/interfaces/list.html). Här används `ArrayList` eftersom det är den typ du har arbetat med.
