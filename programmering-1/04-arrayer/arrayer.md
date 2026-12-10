---
titel: Arrayer
kurs: programmering-1
moment: 04-arrayer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, array, undantag, string]
---

# Arrayer

_Programmering 1 · Moment 4 · Arrayer · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**När användaren matar in uppgifter sparar programmet dem i variabler, en variabel per uppgift. I ett kalkylark som Excel kan det finnas miljontals värden, och alla måste sparas i datorns minne.[^excel] Med en variabel per värde vore det omöjligt. Här kommer arrayer in. De gör det enkelt att hantera stora mängder data.**

> En **array** är en datastruktur som samlar flera värden av samma datatyp. Varje värde kallas ett *element* och identifieras med ett *index*. Det första elementet har alltid index 0. En variabel kan bara innehålla ett värde, medan en array kan innehålla så många värden som du väljer när du skapar den.
>
> På svenska kallas en array även fält eller vektor.

## Vad är en array?

För att förklara skillnaden mellan vanliga variabler och arrayer kan vi likna en variabel vid en låda. Lådan har ett namn och ett innehåll.

```mermaid
flowchart RL
    varde[56] --> variabel[tal]
```

Det motsvarar:

```java
int tal = 56;

// eller
int tal;
tal = 56;
```

En array kan liknas vid en byrå med ett bestämt antal lådor. Varje låda har ett index, så att man kan skilja lådorna åt.

```mermaid
block-beta
    columns 2
    array["talArray"]:2
    index["Index"] varde["Värde"]
    i0["0"] v0["56"]
    i1["1"] v1["12"]
    i2["2"] v2["11"]
    i3["3"] v3["20"]
    i4["4"] v4["32"]
```

En array med namnet `talArray` och plats för fem heltal deklareras och fylls så här:

```java
int[] talArray = new int[5];
talArray[0] = 56;
talArray[1] = 12;
talArray[2] = 11;
talArray[3] = 20;
talArray[4] = 32;
```

Det går också att deklarera arrayen och ge den värden på en och samma rad:

```java
int[] talArray = {56, 12, 11, 20, 32};
```

Så skriver du ut det tredje talet. Lägg märke till att det tredje talet har index 2.

```java
System.out.println(talArray[2]); // Skriver ut 11
```

En array har egenskapen `length`, som ger antalet element:

```java
System.out.println(talArray.length); // Skriver ut 5
```

Det sista elementet har alltså index `talArray.length - 1`. Det gäller alla arrayer, oavsett storlek och typ.

## In- och utmatning

Det enklaste sättet att visa in- och utmatning med en array är ett exempel.

#### Exempel: fyra tal

Programmet läser in fyra decimaltal och skriver sedan ut dem.[^locale]

```java
import java.util.Scanner;

public class ArrayTest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        double[] talArray = new double[4];

        System.out.println("Mata in fyra decimaltal");
        talArray[0] = input.nextDouble();
        talArray[1] = input.nextDouble();
        talArray[2] = input.nextDouble();
        talArray[3] = input.nextDouble();

        System.out.println("Talen i arrayen: " + talArray[0] + " " + talArray[1] + " "
                + talArray[2] + " " + talArray[3]);
    }
}
```

## Mer om felhantering

Ett vanligt fel är att använda ett index som inte finns, ofta för att man glömmer att det sista indexet är antalet element minus 1.

#### Exempel: felaktigt index

Med det här exemplet kan du framkalla fel och sedan åtgärda dem.

```java
import java.util.Scanner;

public class ArrayException {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        String[] textArray = {"Henrik", "Ewa", "Linus", "Sara", "Jessica"};

        System.out.println("Vilket index i arrayen vill du skriva ut?");
        int index = input.nextInt();
        System.out.println("På index " + index + " finns " + textArray[index]);
    }
}
```

Arrayen innehåller fem strängar, så den sista har index 4. Om du skriver in ett heltal som är 5 eller större, eller ett negativt tal, avbryts programmet med undantaget:

```text
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException
```

För att åtgärda det lägger du en `try-catch`-sats runt den sista raden:

```java
try {
    System.out.println("På index " + index + " finns " + textArray[index]);
} catch (ArrayIndexOutOfBoundsException e) {
    System.out.println("Felaktigt index!\nProva ett nytt index.");
}
```

Tyvärr kan även ett annat fel uppstå. Om du skriver in 1,3 som index avbryts programmet med undantaget `InputMismatchException`. Det beror på att programmet förväntar sig ett heltal. För att förklara felet för användaren kan du lägga till ytterligare ett `catch`-block. Då måste också raden som läser in index ligga i `try`-blocket.

```java
try {
    int index = input.nextInt();
    System.out.println("På index " + index + " finns " + textArray[index]);
} catch (ArrayIndexOutOfBoundsException e) {
    System.out.println("Index saknas!\nProva ett nytt index.");
} catch (InputMismatchException e) {
    System.out.println("Felaktigt format på index!\nProva ett nytt index.");
}
```

Ska båda felen hanteras på samma sätt kan ett `catch`-block fånga flera undantagstyper. Typerna skiljs åt med `|`.[^multicatch]

```java
import java.util.InputMismatchException;
import java.util.Scanner;

public class ArrayException {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        String[] textArray = {"Henrik", "Ewa", "Linus", "Sara", "Jessica"};

        System.out.println("Vilket index i arrayen vill du skriva ut?");
        try {
            int index = input.nextInt();
            System.out.println("På index " + index + " finns " + textArray[index]);
        } catch (ArrayIndexOutOfBoundsException | InputMismatchException e) {
            System.out.println("Felaktigt index!\nProva ett nytt index.");
        }
    }
}
```

## Byt plats på två element

*Swap* är engelska för byta. Ordet är vanligt inom programmering och betyder här att två element i en array byter plats. Tekniken kommer till nytta när du senare arbetar med sorteringsalgoritmer.

#### Exempel: byt plats på första och sista elementet

Exemplet byter plats på det första och det sista elementet i en array. För att koden ska fungera för alla arrayer används `length - 1` som index för det sista elementet.

En tillfällig variabel, `temp`, sparar värdet på index 0.

**Pseudokod för algoritmen**

```text
temp = array[0]
array[0] = array[length - 1]
array[length - 1] = temp
```

```mermaid
flowchart TB
    fore["Index: 0, 1, 2, 3<br/>Värden: 6, 3, 7, 1"]
    fore -->|"1. Kopiera 6 från index 0 till temp"| steg1["Array: 6, 3, 7, 1<br/>temp = 6"]
    steg1 -->|"2. Kopiera 1 från index 3 till index 0"| steg2["Array: 1, 3, 7, 1<br/>temp = 6"]
    steg2 -->|"3. Kopiera 6 från temp till index 3"| efter["Array: 1, 3, 7, 6"]
```

Värdet i `array[0]` sparas i `temp`, eftersom det skrivs över när det sista elementets värde kopieras till `array[0]`.

Hela programmet:

```java
public class Swap {

    public static void main(String[] args) {
        int[] array = {6, 3, 7, 1};

        System.out.println("Före: array[0] = " + array[0] + ", "
                + "array[length - 1] = " + array[array.length - 1]);

        int temp = array[0];
        array[0] = array[array.length - 1];
        array[array.length - 1] = temp;

        System.out.println("Efter: array[0] = " + array[0] + ", "
                + "array[length - 1] = " + array[array.length - 1]);
    }
}
```

Programmet fungerar även om du ändrar storleken på arrayen. Det beror bland annat på raden:

```java
array[0] = array[array.length - 1];
```

Eftersom `array.length` är antalet element är det sista indexet **alltid** `array.length - 1`.

## Klassen String

I äldre programspråk, som C, sparas text ofta i en array av tecken. I Java kan det se ut så här:

```java
Scanner input = new Scanner(System.in);
char[] txt = input.next().toCharArray();
System.out.println(txt);
```

I dag har de flesta programspråk en egen typ för text. I Java är det klassen `String`. Till skillnad från de *primitiva datatyperna*, som `int`, `double` och `char`, är `String` en klass med metoder för att bearbeta text.

En `String` är ingen array, men varje tecken har ett index, och med olika metoder kommer du åt tecknen.

Antag att vi har:

```java
String txt = "Henrik Bygren";
```

Då kan bland annat följande metoder användas:

| Metodanrop | Returnerar | Anmärkning |
| --- | --- | --- |
| `txt.charAt(2)` | `'n'` | Tecknet med index 2. |
| `txt.length()` | `13` | Antalet tecken i strängen. |
| `String[] txtArray = txt.split(" ");` | `txtArray[0]` är `"Henrik"` och `txtArray[1]` är `"Bygren"` | Delar upp strängen vid mellanslagen. |
| `txt.substring(0, 6)` | `"Henrik"` | Från och med index 0 till index 6. Tecknet med index 6 ingår inte. |
| `txt.substring(7)` | `"Bygren"` | Från och med index 7 till slutet. |

Fler metoder finns i 📖 [API-dokumentationen för String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html).

#### Exempel: strängmetoder

Exemplet visar hur metoderna i tabellen fungerar. Kör programmet och byt ut värdet på `txt` för att se vad som händer.

```java
public class StringTest {

    public static void main(String[] args) {
        String txt = "Henrik Bygren";

        System.out.println(txt.charAt(2));
        System.out.println(txt.length());

        String[] txtArray = txt.split(" ");
        System.out.println(txtArray[0] + ", " + txtArray[1]);

        System.out.println(txt.substring(0, 6));
        System.out.println(txt.substring(7));
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Arrays](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/arrays.html): Oracles genomgång av arrayer.

[^excel]: Ett kalkylblad i Excel har 1 048 576 rader och 16 384 kolumner. Originalet talade om upp mot tusen värden. 🌐 [Specifikationer och begränsningar i Excel, Microsoft](https://support.microsoft.com/sv-se/office/specifikationer-och-begr%C3%A4nsningar-i-excel-1672b34d-7043-467e-8e27-269d656771c3).

[^locale]: `Scanner` tolkar decimaltal enligt datorns språkinställning. Med svenska inställningar skriver du decimalkomma, till exempel `2,5`. 📖 [API-dokumentationen för Scanner](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).

[^multicatch]: Ett `catch`-block för flera undantagstyper finns sedan Java 7. Originalet fångade i stället `Exception`, som fångar nästan alla undantag. Det fungerar, men döljer även fel du inte räknat med. 📖 [The Java Tutorials: The catch Blocks](https://docs.oracle.com/javase/tutorial/essential/exceptions/catch.html).
