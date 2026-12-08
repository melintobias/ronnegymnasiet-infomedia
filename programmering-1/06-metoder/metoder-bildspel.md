---
titel: Metoder i korthet
kurs: programmering-1
moment: 06-metoder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, metoder, parametrar, räckvidd, javadoc, rekursion]
---

# Metoder i korthet

_Programmering 1 · Moment 6 · Metoder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](metoder.md). Avsnitten motsvarar filmerna M 6.1–6.5 i [momentets README](README.md#filmer).

## Vad är en metod?

En metod

- är en avgränsad del av programmet.
- utför en bestämd uppgift.
- kan ta emot data och returnera data.

I vissa programspråk kallas metoder *funktioner*. En metod kan liknas vid en svart låda. Se [Vad är en metod?](metoder.md#vad-är-en-metod)

![En svart låda med namnet kvadrera. Talet 5 går in och 25 kommer ut.](../.img/06-metoder/metoder-kvadrera.png)

## Skapa en metod

En metod ska utföra en bestämd sak, ha ett namn som beskriver vad den gör och ha en kommentar som beskriver den. Variablerna inom parentesen kallas parametrar. Se [Skapa en metod](metoder.md#skapa-en-metod).

```java
/**
 * Beräknar kvadraten av ett heltal.
 */
public static int square(int number) {
    int sqr = number * number;
    return sqr;
}
```

## Anropa en metod

Värdet som returneras sparas i en variabel. Se [Anropa en metod](metoder.md#anropa-en-metod).

```java
int number = 5;
int sqr = square(number); // sqr får värdet 25
```

## Metoder utan returvärde

En metod som inte returnerar något har `void` som returtyp. Se [Metoder utan returvärde](metoder.md#metoder-utan-returvärde).

```java
public static void printStars(int nrOfStars) {
    for (int i = 0; i < nrOfStars; i++) {
        System.out.print('*');
    }
}
```

Anropet `printStars(6);` skriver ut `******`.

## Metoder som anropar metoder

`printRectangle` anropar `printStars` en gång för varje rad. Se [Metoder som anropar metoder](metoder.md#metoder-som-anropar-metoder).

```java
/** Skriver ut en rektangel med stjärnor. */
public static void printRectangle(int width, int height) {
    for (int i = 0; i < height; i++) {
        printStars(width);
        System.out.println(); // Radbrytning inför nästa rad
    }
}
```

## Variablers räckvidd

En variabel finns bara i det kodblock där den deklareras och i block inuti det. En metod har en egen räckvidd, så variabler i olika metoder kan ha samma namn. Se [Variablers livslängd och räckvidd](metoder.md#variablers-livslängd-och-räckvidd).

## Array som parameter

En array kan ta stor plats i minnet. Därför kopieras inte innehållet när arrayen skickas till en metod, utan metoden får en referens till samma array. Ändrar metoden i arrayen ändras den även i `main`. Se [Array som parameter](metoder.md#array-som-parameter).

```java
public static void changeArrayValue(int[] array) {
    array[2] = 100; // Ändrar även arrayen som skickades in
}
```

## Kommentera och dokumentera

Med Javadoc-kommentarer kan Eclipse skapa dokumentation över klasser och metoder. Taggarna `@author`, `@param`, `@return`, `@see`, `@since` och `@version` beskriver koden. Se [Kommentera och dokumentera](metoder.md#kommentera-och-dokumentera).

## Extra: rekursion

Rekursion ingår inte i kursen. En rekursiv metod anropar sig själv. Metoden nedan beräknar fakulteten av ett tal, till exempel 4! = 4 · 3 · 2 · 1 = 24.

```java
public class Factorial {

    public static int factorial(int n) {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        int number = 4;
        int result = factorial(number);

        System.out.println("Fakulteten av " + number + " = " + result);
    }
}
```

Anropet `factorial(4)` beräknas i flera steg:

```text
factorial(4) = 4 · factorial(3)
factorial(3) = 3 · factorial(2)
factorial(2) = 2 · factorial(1)
factorial(1) = 1
```

Villkoret `n <= 1` avslutar rekursionen. Utan det skulle metoden anropa sig själv tills programmet kraschar med `StackOverflowError`.[^rekursion]

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

[^rekursion]: Originalet använde villkoret `n == 1`, som ger oändlig rekursion om metoden anropas med 0 eller ett negativt tal.
