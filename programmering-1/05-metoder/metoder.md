---
titel: Metoder
kurs: programmering-1
moment: 05-metoder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, metoder, parametrar, räckvidd, javadoc]
licens: CC-BY-NC-SA-4.0
---

# Metoder

_Programmering 1 · Moment 5 · Metoder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Hittills har all kod legat i metoden `main`. I större program med tusentals rader kod går det inte. Att skrolla fram och tillbaka för att hitta rätt kod eller felsöka blir ohållbart. Här kommer metoder in.**

## Vad är en metod?

En metod

- är en avgränsad del av programmet.
- utför en bestämd uppgift.
- kan ta emot data och returnera data.

Du kan tänka på en metod som en svart låda. Huvudprogrammet anropar lådan och kan skicka med värden som lådan bearbetar. Sedan kan lådan lämna tillbaka ett resultat till huvudprogrammet.

**Några exempel på svarta lådor**

Lådan tar emot ett tal och lämnar tillbaka talets kvadrat.

```mermaid
flowchart LR
    argument[5] --> metod[kvadrera] --> resultat[25]
```

Lådan tar emot två tal och lämnar tillbaka det minsta.

```mermaid
flowchart LR
    argument["(12, 3)"] --> metod[min] --> resultat[3]
```

Lådan anropas och skriver ut en meny på skärmen. Den tar inte emot något och lämnar inte tillbaka något.

```mermaid
flowchart LR
    anrop[Anrop utan argument] --> metod[skrivMeny]
```

## Skapa en metod

En metod ska

- utföra en bestämd sak, så att programmets delar hålls isär.
- ha ett namn som beskriver vad den gör.
- ha en kommentar som beskriver den.

En metod i Java har följande grundstruktur:

```java
public static returtyp metodnamn(typ variabelnamn, typ variabelnamn, ...) {
    // Kod
    return värde;
}
```

Variablerna inom parentesen kallas **parametrar**. Värdena som skickas med när metoden anropas kallas **argument**.

#### Exempel: kvadrera

Metoden ska kvadrera ett heltal. Den tar emot ett heltal och returnerar kvadraten av det.

```java
public static int square(int number) {
    int sqr = number * number;
    return sqr;
}
```

Så här fungerar koden:

- **`public static`** förklaras i nästa moment, men ska vara med.
- **`int`** före metodnamnet anger vilken typ av värde metoden returnerar, här ett heltal.
- **`square`** är metodens namn.
- **`int number`** anger att metoden tar emot ett heltal och sparar det i parametern `number`. Parametern kan användas i metodens kod.
- **`return sqr`** returnerar värdet i variabeln `sqr`.

Placera gärna metoden före `main`.

## Anropa en metod

Metoden `square` tar emot ett heltal och returnerar ett heltal. Därför behövs en variabel som tar emot det returnerade värdet.

Ett anrop kan se ut så här:

```java
int number = 5;
int sqr = square(number);
```

```mermaid
sequenceDiagram
    participant H as Anropande kod
    participant M as square(int number)
    Note over H: int number = 5
    H->>M: square(number) skickar 5
    Note over M: number * number = 5 · 5 = 25
    M-->>H: returnerar 25
    Note over H: int sqr = 25
```

Efter anropet innehåller `sqr` talet 25, eftersom 5² = 25.

#### Exempel: helt program

Ett fullständigt program med metod och metodanrop:

```java
import java.util.Scanner;

public class SquareTest {

    /**
     * Beräknar kvadraten av ett heltal.
     */
    public static int square(int number) {
        int square = number * number;
        return square;
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Mata in ett heltal");
        int number = input.nextInt();

        int sqr = square(number);
        System.out.println(number + "² = " + sqr);
    }
}
```

## Metoder utan returvärde

> En metod som inte returnerar något värde har nyckelordet **`void`** i stället för en returtyp.

Metoder som bara skriver ut något på skärmen returnerar ofta inget värde.

En metod som skriver ut en meny varken tar emot parametrar eller returnerar något:

```java
public static void printMenu() {
    System.out.println("[1] Skriv in ett tal");
    System.out.println("[2] Summera");
    System.out.println("[3] Beräkna medelvärde");
    System.out.println("[4] Avsluta");
}
```

#### Exempel: stjärnor

Metoden skriver ut stjärnor på en rad. Parametern `nrOfStars` bestämmer hur många.

```java
public static void printStars(int nrOfStars) {
    for (int i = 0; i < nrOfStars; i++) {
        System.out.print('*');
    }
}
```

Anropet `printStars(6);` i `main` ger utskriften:

```text
******
```

## Metoder som anropar metoder

Metoder kan anropa andra metoder. `main` är inget undantag.

Ibland är det en fördel att dela upp ett problem i delproblem. I nästa exempel ska en rektangel skrivas ut, alltså ett antal rader med lika många stjärnor på varje rad.

Med metoden `printStars` från [exemplet med stjärnor](#exempel-stjärnor), som skriver ut en rad stjärnor, behöver metoden för rektangeln, `printRectangle`, bara anropa `printStars` för varje rad.

#### Exempel: rektangel

```java
import java.util.Scanner;

public class RectangleTest {

    /** Skriver ut en rad med stjärnor. */
    public static void printStars(int nrOfStars) {
        for (int i = 0; i < nrOfStars; i++) {
            System.out.print('*');
        }
    }

    /** Skriver ut en rektangel med stjärnor. */
    public static void printRectangle(int width, int height) {
        for (int i = 0; i < height; i++) {
            printStars(width);
            System.out.println(); // Radbrytning inför nästa rad
        }
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Ange höjd och bredd på rektangeln du vill rita:");
        int height = input.nextInt();
        int width = input.nextInt();

        printRectangle(width, height);
    }
}
```

Exempel på körning:

```text
Ange höjd och bredd på rektangeln du vill rita:
3 5
*****
*****
*****
```

## Variablers livslängd och räckvidd

> En variabel finns bara inom sin **räckvidd** (scope). I Java är räckvidden det kodblock där variabeln deklareras, avgränsat av `{` och `}`, inklusive block inuti det. En metod har en egen räckvidd. Därför kan variabler med samma namn deklareras i olika metoder.

I [exemplet med ett helt program](#exempel-helt-program) deklareras `number` på två ställen, dels i `main`, dels som parameter till `square`. Det går bra eftersom variablerna har olika räckvidd.

**Exempel på variablers räckvidd**

```java
public class Scope { // Räckvidd 0
    static int var0; // Synlig i hela klassen, även i metoder

    public static void main(String[] args) { // Räckvidd 1
        int var1; // Synlig i hela main, alltså 1, 2, 3A och 3B, men inte i andra metoder

        { // Räckvidd 2
            int var2; // Synlig i 2, 3A och 3B

            { // Räckvidd 3A
                int var3a; // Synlig bara i 3A
            }

            { // Räckvidd 3B
                int var3b; // Synlig bara i 3B
            }
        }
    }
}
```

### Klassvariabler

I exemplet ovan deklareras `var0` med **`static`**. Variabler som inte ligger i någon metod måste just nu deklareras så. De kallas klassvariabler och är synliga i hela klassen, även i metoder. Varför `static` behövs förklaras i nästa moment.

## Array som parameter

> När en array skickas till en metod kopieras inte arrayens innehåll. Metoden får i stället en kopia av **referensen**, adressen till arrayen i minnet. Ändrar metoden i arrayen ändras alltså arrayen i `main` också, eftersom det är **samma array**.[^referens]

Nästa exempel visar skillnaden mellan att skicka en array och en vanlig variabel som argument.

#### Exempel: referens

Programmet har två metoder som båda försöker ändra värdet de får. För arrayen ändras elementet med index 2.

```java
public class ArrayReference {

    public static void changeValue(int tal) {
        tal = 100;
    }

    public static void changeArrayValue(int[] array) {
        array[2] = 100;
    }

    public static void main(String[] args) {
        int tal = 5;
        int[] talArray = {1, 2, 3, 4, 5};

        System.out.println("Före anrop är tal = " + tal);
        System.out.println("Före anrop är talArray[2] = " + talArray[2]);

        changeValue(tal);
        changeArrayValue(talArray);

        System.out.println("\nEfter anrop är tal = " + tal);
        System.out.println("Efter anrop är talArray[2] = " + talArray[2]);
    }
}
```

Utskrift:

```text
Före anrop är tal = 5
Före anrop är talArray[2] = 3

Efter anrop är tal = 5
Efter anrop är talArray[2] = 100
```

Variabeln `tal` i `main` är inte samma variabel som parametern `tal` i `changeValue`, trots att de har samma namn. När `changeValue` anropas kopieras **värdet** i `tal` till parametern. Därför behåller `tal` i `main` sitt värde.

När `changeArrayValue` anropas kopieras bara **referensen** till arrayen. När metoden ändrar i `array` ändras därför också `talArray` i `main`.

#### Exempel: medelvärde

Programmet beräknar medelvärdet av decimaltalen i en array. Medelvärdet beräknas så här:

1. Beräkna summan av alla tal i arrayen.
2. Dela summan med antalet tal.

Problemet kan delas i två delar: en metod summerar talen, och metoden som beräknar medelvärdet använder den.

```java
public class AverageTest {

    /** Summerar talen i en array. */
    public static double sum(double[] array) {
        double sum = 0;
        for (int i = 0; i < array.length; i++) {
            sum += array[i];
        }
        return sum;
    }

    /** Beräknar medelvärdet av talen i en array. */
    public static double average(double[] array) {
        double average = sum(array) / array.length;
        return average;
    }

    public static void main(String[] args) {
        double[] talArray = {1.3, 4.55, 6.9, 3.4};
        System.out.println("Medel = " + average(talArray));
    }
}
```

Problemet går också att lösa med en enda metod:

```java
public static double average(double[] array) {
    double sum = 0;
    for (int i = 0; i < array.length; i++) {
        sum += array[i];
    }
    return sum / array.length;
}
```

#### Exempel: okänt antal värden

Ska programmet läsa in ett okänt antal värden kan du skapa en stor array och en heltalsvariabel, `length`, som ökar med 1 varje gång ett värde sparas i arrayen:

```java
double[] talArray = new double[100];
int length = 0;
```

Metoden `average` får då `length` som parameter, så att den bara räknar med de element som används.[^locale]

```java
import java.util.Scanner;

public class AverageInput {

    /** Beräknar medelvärdet av de första length talen i en array. */
    public static double average(double[] array, int length) {
        double sum = 0;
        for (int i = 0; i < length; i++) {
            sum += array[i];
        }
        return sum / length;
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        double[] talArray = new double[100];
        int length = 0;
        double value;

        System.out.println("Mata in talen som medelvärdet ska beräknas för. Avsluta med -1.");
        do {
            value = input.nextDouble();
            if (value >= 0) {
                talArray[length] = value;
                length++;
            }
        } while (value >= 0 && length < talArray.length);

        System.out.println("Medel = " + average(talArray, length));
    }
}
```

Ett alternativ, men sämre, är att göra `length` till en klassvariabel som är synlig i hela klassen. Då deklareras `length` med `static` överst i klassen, utanför alla metoder, och behöver inte skickas som parameter.[^global]

En förkortad version visar ändringarna:

```java
public class AverageInput {
    /** Klassvariabel, synlig i hela klassen */
    static int length = 0;

    /** Beräknar medelvärdet av de första length talen i en array. */
    public static double average(double[] array) {
        double sum = 0;
        for (int i = 0; i < length; i++) {
            sum += array[i];
        }
        return sum / length;
    }

    public static void main(String[] args) {
        // Borttagen kod
        System.out.println("Medel = " + average(talArray));
    }
}
```

## Kommentera och dokumentera

Kommenterar du klasser och metoder enligt Javadoc-standarden kan Eclipse skapa dokumentation över dem. Kommentarerna blir då också enhetliga.

Javadoc har ett antal taggar:

| Tagg | Beskrivning |
| --- | --- |
| `@author` | Utvecklarens namn. |
| `@param` | Beskriver en parameter till metoden. |
| `@return` | Beskriver vad metoden returnerar. |
| `@see` | Hänvisar till en annan metod eller klass, till exempel en metod som används. |
| `@since` | Version eller datum då klassen eller metoden tillkom. |
| `@version` | Kodens version. Uppdateras när koden ändras. |

En kommentar till en klass ser ut så här:

```java
/**
 * En beskrivning av klassen.
 *
 * @author Ditt namn
 * @since Datum när klassen skapades
 * @version Versionsnummer eller datum
 */
```

En kommentar till en metod kan se ut så här:

```java
/**
 * Beräknar kvadraten av ett heltal.
 *
 * @param number talet som ska kvadreras
 * @return kvadraten av talet
 */
```

#### Exempel: kommenterad klass

Ett fullständigt exempel med kommentarer:

```java
import java.util.Scanner;

/**
 * Klassen testar metoder för medelvärdesberäkning.
 *
 * @author Henrik Bygren
 * @since 2016-04-01
 * @version 1.0
 */
public class AverageTest {

    /**
     * Summerar talen i en array.
     *
     * @param array arrayen som ska summeras
     * @param length antalet värden som används i arrayen
     * @return summan av värdena i arrayen
     */
    public static double sum(double[] array, int length) {
        double sum = 0;
        for (int i = 0; i < length; i++) {
            sum += array[i];
        }
        return sum;
    }

    /**
     * Beräknar medelvärdet av talen i en array.
     *
     * @param array arrayen vars medelvärde ska beräknas
     * @param length antalet värden som används i arrayen
     * @return medelvärdet av värdena i arrayen
     * @see #sum(double[], int)
     */
    public static double average(double[] array, int length) {
        double average = sum(array, length) / length;
        return average;
    }

    /**
     * Läser in tal och skriver ut medelvärdet.
     *
     * @param args används inte
     */
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        double[] talArray = new double[100];
        int length = 0;

        System.out.println("Hur många tal vill du mata in?");
        int count = input.nextInt();
        while (length < count && length < talArray.length) {
            talArray[length] = input.nextDouble();
            length++;
        }

        System.out.println("Medel = " + average(talArray, length));
    }
}
```

Dokumentationen skapar du med ***Project › Generate Javadoc*** i Eclipse. Följ anvisningarna och spara. Resultatet blir webbsidor där klassen och metoderna beskrivs utifrån kommentarerna.[^javadoc]

## Fördjupning om rekursion

En rekursiv metod anropar sig själv. Fakulteten av 4 är 4 · 3 · 2 · 1 = 24. Varje anrop i exemplet multiplicerar sitt tal med resultatet för talet närmast under. Vid 0 eller 1 ger metoden 1 direkt. Det är basfallet som avslutar kedjan.

~~~java
public class Factorial {
    public static int factorial(int number) {
        if (number < 0 || number > 12) {
            throw new IllegalArgumentException("Ange ett tal från 0 till 12.");
        }
        if (number <= 1) {
            return 1;
        }
        return number * factorial(number - 1);
    }

    public static void main(String[] args) {
        System.out.println("Fakulteten av 4 = " + factorial(4));
    }
}
~~~

För 4 blir anropen `factorial(4)`, `factorial(3)`, `factorial(2)` och `factorial(1)`. Resultaten kommer tillbaka i omvänd ordning. Intervallet 0–12 gör att resultatet ryms i en `int`. Utan ett basfall som nås kan anropen överskrida utrymmet för metodanrop och ge `StackOverflowError`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Defining Methods](https://docs.oracle.com/javase/tutorial/java/javaOO/methods.html): Oracles genomgång av metoder.
- 🌐 [How to Write Doc Comments for the Javadoc Tool](https://web.archive.org/web/20261021021816/https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html): Oracles riktlinjer för Javadoc-kommentarer, i en arkiverad version eftersom Oracle har tagit bort sidan.
- 📖⭐ [JavaDoc Documentation Comment Specification för JDK 25](https://docs.oracle.com/en/java/javase/25/docs/specs/javadoc/doc-comment-spec.html): den aktuella specifikationen av Javadoc-kommentarer, mer teknisk än riktlinjerna ovan.

[^referens]: Java skickar alltid argument som värden. För en array är värdet en referens. Metoden kan därför ändra arrayens element, men inte få variabeln i `main` att peka på en annan array. 📖 [The Java Tutorials: Passing Information to a Method or a Constructor](https://docs.oracle.com/javase/tutorial/java/javaOO/arguments.html).

[^locale]: `Scanner` tolkar decimaltal enligt datorns språkinställning. Med svenska inställningar skriver du decimalkomma, till exempel `2,5`. 📖 [API-dokumentationen för Scanner](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).

[^global]: En variabel som alla metoder kan ändra gör det svårare att se var ett värde ändras och att återanvända metoden. Parametrar visar tydligt vad metoden behöver.

[^javadoc]: Du kan också skapa dokumentationen i en terminal med kommandot `javadoc -d doc AverageTest.java`. 📖 [Javadoc-verktyget, Oracle](https://docs.oracle.com/en/java/javase/25/javadoc/javadoc-tool.html).
