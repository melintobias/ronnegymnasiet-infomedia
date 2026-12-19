---
titel: Selektioner och felhantering
kurs: programmering-1
moment: 02-selektioner-och-felhantering
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, selektion, villkor, operatorer, switch, undantag]
licens: CC-BY-NC-SA-4.0
---

# Selektioner och felhantering

_Programmering 1 · Moment 2 · Selektioner och felhantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Med selektioner kan programmet välja olika vägar beroende på ett tillstånd. Tillståndet prövas med ett villkor som är antingen sant eller falskt, `true` eller `false`. Momentet tar upp två sorters villkorssatser:

- **if-else-satsen** leder programmet åt ett av två håll beroende på ett villkor.
- **switch-satsen** leder programmet åt ett av flera håll och passar till exempel för menyval.

Sist i genomgången kommer felhantering med Eclipses debugger och `try-catch`.

Exempel som du bör testa själv är markerade med 🛠️.

## Villkor och if-else-satsen

Vid en selektion kontrollerar programmet om ett **villkor** är `true` eller `false` och kör olika kodblock beroende på svaret.

### Exempel: myndig

Ett program ska avgöra om en person är myndig. Om den inmatade åldern är 18 eller mer är personen myndig. Annars är personen inte myndig.

Som aktivitetsdiagram:

```mermaid
flowchart TD
    start([Start]) --> las[/Läs in age/]
    las --> villkor{age >= 18}
    villkor -- true --> myndig[/Skriv: Myndig/]
    villkor -- false --> omyndig[/Skriv: Omyndig/]
    myndig --> stopp([Stopp])
    omyndig --> stopp
```

Som pseudokod:

```text
Läs age
Om age >= 18
    Skriv "Myndig"
annars
    Skriv "Omyndig"
```

I Java:

```java
import java.util.Scanner;

public class AdultTest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Ange din ålder:");
        int age = input.nextInt();

        if (age >= 18) {
            System.out.println("Myndig");
        } else {
            System.out.println("Omyndig");
        }
    }
}
```

Programmet utvärderar villkoret `age >= 18`. Om det är `true` körs kodblocket direkt efter `if`. Om det är `false` körs kodblocket efter `else`.

| `age` | `age >= 18` |
| :-: | :-: |
| 15 | `false` |
| 18 | `true` |
| 20 | `true` |

## Operatorer

Operatorerna i villkor kan delas in i två grupper: jämförelseoperatorer och logiska operatorer.

### Jämförelseoperatorer

Jämförelseoperatorer jämför två värden. I exemplen är `age = 18`.

| Operator | Namn | Exempel | Resultat |
| :-: | --- | --- | --- |
| `==` | Lika med | `age == 15`<br>`age == 18` | `false`<br>`true` |
| `!=` | Skilt från | `age != 15`<br>`age != 18` | `true`<br>`false` |
| `>` | Större än | `age > 15`<br>`age > 18` | `true`<br>`false` |
| `>=` | Större än eller lika med | `age >= 15`<br>`age >= 18` | `true`<br>`true` |
| `<` | Mindre än | `age < 15`<br>`age < 18` | `false`<br>`false` |
| `<=` | Mindre än eller lika med | `age <= 15`<br>`age <= 18` | `false`<br>`true` |

**Tänk på!** Likhet jämförs med dubbla likhetstecken, `==`. Ett enkelt likhetstecken, `=`, betyder tilldelning. Att blanda ihop dem är ett vanligt fel. I Java ger `if (age = 18)` ett kompileringsfel, eftersom villkoret måste vara av typen `boolean`.[^tilldelning]

### Logiska operatorer

Med logiska operatorer kan du pröva flera villkor samtidigt. De motsvarar grindarna i digitaltekniken, där 0 betyder falskt och 1 sant. Det är inte konstigt, eftersom datorn är byggd av digitala kretsar.

I exemplen är `age = 18`.

| Operator | Namn | Exempel | Resultat | Kommentar |
| :-: | --- | --- | --- | --- |
| `&&` | OCH | `age > 13 && age < 19`<br>`age > 13 && age < 17`<br>`age < 13 && age > 65` | `true`<br>`false`<br>`false` | Båda sanna<br>Ett falskt<br>Båda falska |
| `\|\|` | ELLER | `age > 13 \|\| age < 19`<br>`age > 13 \|\| age < 17`<br>`age < 13 \|\| age > 65` | `true`<br>`true`<br>`false` | Båda sanna<br>Ett sant<br>Båda falska |
| `!` | ICKE | `!(age > 13)`<br>`!(age > 30)` | `false`<br>`true` | `true` blir `false`<br>`false` blir `true` |

I digitaltekniken används sanningstabeller. A och B står för två villkor, T för `true` och F för `false`.

| A | B | A `&&` B | A `\|\|` B | `!`A |
| :-: | :-: | :-: | :-: | :-: |
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

#### Exempel: tonåring

Programmet ska avgöra om en person är tonåring, det vill säga 13 år eller äldre **och** 19 år eller yngre. Villkoret blir:

*age* ≥ 13 **OCH** *age* ≤ 19

I Java och många andra språk skrivs OCH som `&&`. Uttrycket blir bara `true` om båda villkoren är sanna:

```java
import java.util.Scanner;

public class TeenageTest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Ange din ålder:");
        int age = input.nextInt();

        if (age >= 13 && age <= 19) {
            System.out.println("Tonåring");
        } else {
            System.out.println("Inte tonåring");
        }
    }
}
```

#### Exempel: tärningsspel

Programmet kastar två tärningar. Om minst en av dem visar en sexa vinner du. Annars förlorar du. Det logiska uttrycket blir enklast att skriva om du först formulerar det på svenska: ”Om den ena tärningen är en sexa **eller** den andra tärningen är en sexa blir det vinst.” I Java skrivs ELLER som `||`.

```java
import java.util.Random;

public class DiceGame {

    public static void main(String[] args) {
        Random random = new Random();

        int diceOne = random.nextInt(1, 7); // Slumptal från 1 till och med 6
        int diceTwo = random.nextInt(1, 7);

        System.out.println("Tärning 1: " + diceOne);
        System.out.println("Tärning 2: " + diceTwo);

        if (diceOne == 6 || diceTwo == 6) {
            System.out.println("Vinst");
        } else {
            System.out.println("Förlust");
        }
    }
}
```

`nextInt(1, 7)` ger ett heltal från och med 1 till, men inte med, 7.[^random]

## Mer om if-else-satser

### if utan else

En `if`-sats behöver inte ha något `else`. Tärningsspelet kan skrivas så här:

```java
String result = "Förlust";
if (diceOne == 6 || diceTwo == 6) {
    result = "Vinst";
}
System.out.println(result);
```

### if-else-if

En `if-else`-sats leder bara programmet åt två håll. En meny med fler alternativ behöver fler vägar. Då kan du lägga en ny `if-else`-sats efter `else`.

#### Exempel: meny

Användaren matar in ålder, längd och vikt. Sedan visas en meny med fyra alternativ, och programmet gör olika beräkningar beroende på valet.

Stommen för valet ser ut så här:

```java
int choice = input.nextInt();
if (choice == 1) {
    // Kod för val 1
} else if (choice == 2) {
    // Kod för val 2
} else if (choice == 3) {
    // Kod för val 3
} else if (choice == 4) {
    // Kod för val 4
}
```

Hela programmet:

```java
import java.util.Scanner;

public class Menu {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Mata in ålder, längd (m) och vikt (kg):");
        int age = input.nextInt();
        double height = input.nextDouble();
        int weight = input.nextInt();

        System.out.println("[1] Beräkna BMI");
        System.out.println("[2] År kvar till pension");
        System.out.println("[3] Nästa jämna födelsedag");
        System.out.println("[4] Din längd om 10 år (för barn)");
        int choice = input.nextInt();

        if (choice == 1) {
            double bmi = weight / (height * height);
            System.out.println("BMI = " + bmi);
        } else if (choice == 2) {
            int yearsToRetirement = 65 - age;
            System.out.println("År till pension = " + yearsToRetirement);
        } else if (choice == 3) {
            int yearsToNextDecade = (age / 10 + 1) * 10 - age;
            System.out.println("Nästa jämna födelsedag om " + yearsToNextDecade + " år");
        } else if (choice == 4) {
            double newHeight = 0.32 * Math.log(age + 10) + 0.66;
            System.out.println("Längd om 10 år = " + newHeight + " m");
        } else {
            System.out.println("Felaktigt val");
        }
    }
}
```

Längden skrivs med decimalkomma när datorn har svenska inställningar, till exempel `1,75`.[^locale] Formeln i val 4 är påhittad för exemplet och fungerar ungefär för barn mellan 1 och 14 år.

Menyn skulle också kunna skrivas med fristående `if`-satser:

```java
if (choice == 1) {
    // Kod för val 1
}
if (choice == 2) {
    // Kod för val 2
}
if (choice == 3) {
    // Kod för val 3
}
if (choice == 4) {
    // Kod för val 4
}
```

Resultatet blir detsamma, men programmet prövar alla villkor även när det första redan har stämt. Med `else if` avbryts prövningen när ett villkor är sant. Du kan inte heller lägga till ett gemensamt `else` för felaktiga val.

### Jämföra strängar

Använd inte `==` för att jämföra strängars innehåll. `==` jämför om två variabler refererar till samma objekt, och två strängar med samma text kan vara olika objekt. Klassen `String` har i stället metoder för jämförelser. 📖 [API-dokumentationen för String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html).

| Metod | Returnerar |
| --- | --- |
| `text1.equals(text2)` | `true` om strängarna är lika, annars `false` |
| `text1.equalsIgnoreCase(text2)` | Som ovan, men skiljer inte på gemener och versaler |
| `text1.compareTo(text2)` | 0 om strängarna är lika, ett negativt tal om `text1` kommer före `text2` i teckenordning och annars ett positivt tal |

#### Exempel: jämföra två ord 🛠️

```java
import java.util.Scanner;

public class StringCompare {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Mata in två ord att jämföra:");
        String text1 = input.next();
        String text2 = input.next();

        if (text1.equals(text2)) {
            System.out.println("Samma text");
        } else {
            System.out.println("Olika texter");
        }
    }
}
```

Testa programmet med olika ord. Byt också ut `equals` mot de andra metoderna i tabellen.

## switch-satsen

I menyexemplet användes `if-else-if` för att välja mellan fler än två alternativ. Ofta passar en `switch`-sats bättre. Den väljer kodavsnitt utifrån värdet i en variabel:

```text
switch (variabel) {
    case värde1 -> sats;
    case värde2 -> sats;
    case värde3, värde4 -> sats;
    default -> sats;
}
```

Bara det fall som matchar körs. Matchar inget fall körs koden efter `default`, som är frivillig. Behövs flera satser i ett fall skriver du dem inom klammerparenteser.[^switch]

Byt ut `if-else-if` i menyexemplet mot koden nedan:

```java
switch (choice) {
    case 1 -> {
        double bmi = weight / (height * height);
        System.out.println("BMI = " + bmi);
    }
    case 2 -> {
        int yearsToRetirement = 65 - age;
        System.out.println("År till pension = " + yearsToRetirement);
    }
    case 3 -> {
        int yearsToNextDecade = (age / 10 + 1) * 10 - age;
        System.out.println("Nästa jämna födelsedag om " + yearsToNextDecade + " år");
    }
    case 4 -> {
        double newHeight = 0.32 * Math.log(age + 10) + 0.66;
        System.out.println("Längd om 10 år = " + newHeight + " m");
    }
    default -> System.out.println("Felaktigt val");
}
```

## Datatypen boolean

En variabel av typen `boolean` kan bara ha värdet `true` eller `false`. I tonåringsexemplet kan villkoret sparas i en variabel:

```java
boolean isTeenager = age >= 13 && age <= 19;
if (isTeenager) {
    System.out.println("Tonåring!");
} else {
    System.out.println("Inte tonåring!");
}
```

## Variablers synlighet

En variabel är synlig från raden där den deklareras till slutet av kodblocket, alltså till närmaste `}`. Området där en variabel är synlig kallas dess *räckvidd* (scope). En variabel som deklareras i en `if`-sats kan bara användas där. En variabel som deklareras i `main` före `if`-satsen kan användas i `if`-satsen.

```java
int total = 0;           // Synlig i resten av main
if (total == 0) {
    int nr = 1;          // Synlig bara i detta kodblock
    total = total + nr;
} else {
    // nr finns inte här
}
// nr finns inte här heller, men total gör det
```

## Felhantering

Det är vanligt att program kraschar under utvecklingen, men felen måste åtgärdas innan programmet lämnas ut.

### Eclipses debugger

Med Eclipses debugger kan du köra programmet steg för steg och se variablernas värden. Filmen 🎞️ [M 3.5 Eclipses debugger](https://youtu.be/nEX2e9dcAuw) visar hur den fungerar.

### try-catch-satsen

Vissa fel beror på hur användaren använder programmet, till exempel att någon skriver text i stället för ett tal. Ett annat fel kan vara att en fil inte går att läsa. Programmet ska inte krascha i sådana lägen utan i stället berätta vad som gick fel.

En `try-catch`-sats har två delar. I `try` skriver du koden där något kan gå fel. Om ett *undantag* (exception) uppstår avbryts resten av `try`-blocket, och koden i `catch` körs i stället. Programmet kraschar alltså inte.

```text
try {
    sats;
    sats som kan gå fel;
    sats;
} catch (Undantagstyp e) {
    sats som hanterar felet;
}
```

`catch` tar emot undantaget som en parameter. Typen anger vilka undantag som fångas. `Exception` fångar nästan alla, men fånga hellre de specifika undantag du förväntar dig.

#### Exempel: division

Programmet läser in två tal och dividerar dem. Först körs det utan felhantering. Skriv en bokstav i stället för ett tal för att få programmet att krascha.

```java
import java.util.Scanner;

public class Division {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Mata in två tal: ");
        double numberOne = input.nextDouble();
        double numberTwo = input.nextDouble();

        double ratio = numberOne / numberTwo;
        System.out.println("Kvoten = " + ratio);
    }
}
```

Programmet avbryts med felmeddelandet:

```text
Exception in thread "main" java.util.InputMismatchException
```

För att bara hantera det felet ska parametern i `catch` vara av typen `InputMismatchException`.

Variabler som deklareras i `try`-blocket finns bara där. Beräkningen av kvoten ligger efter blocket, så `numberOne` och `numberTwo` deklareras före `try`. De får startvärdet 0, eftersom inläsningen kan misslyckas innan de har fått ett värde.

```java
import java.util.InputMismatchException;
import java.util.Scanner;

public class DivisionWithCheck {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        double numberOne = 0;
        double numberTwo = 0;

        System.out.print("Mata in två tal: ");
        try {
            numberOne = input.nextDouble();
            numberTwo = input.nextDouble();
        } catch (InputMismatchException e) {
            System.out.println("Felaktig inmatning");
        }

        double ratio = numberOne / numberTwo;
        System.out.println("Kvoten = " + ratio);
    }
}
```

Ett problem återstår: division med noll. För flyttal ger det inget undantag utan resultatet `Infinity` eller `NaN` (inte ett tal).[^noll] Lägg därför beräkningen i en `if`-sats som kontrollerar att `numberTwo` är skilt från 0.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Control Flow Statements](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/flow.html): Oracles genomgång av `if`, `switch` och andra styrsatser.

[^tilldelning]: I språk som C är `if (age = 18)` tillåtet och ger ett logiskt fel som är svårt att hitta. I Java kompilerar det bara när variabeln är av typen `boolean`, till exempel `if (done = true)`.

[^random]: Metoden `nextInt(från, till)` finns sedan Java 17. I äldre kod används ofta `(int) (Math.random() * 6) + 1`, som ger samma resultat. 📖 [API-dokumentationen för RandomGenerator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/random/RandomGenerator.html#nextInt(int,int)).

[^locale]: `Scanner` tolkar decimaltal enligt datorns språkinställning. 📖 [API-dokumentationen för Scanner](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).

[^switch]: Pilsyntaxen finns sedan Java 14. 📖 [JEP 361](https://openjdk.org/jeps/361). Tidigare skrevs varje fall med kolon och avslutades med `break`, till exempel `case 1: ... break;`. Utan `break` fortsätter körningen in i nästa fall. Den formen finns kvar och visas i filmen 🎞️ [M 3.3 Switch-Case](https://youtu.be/ltKRwNHomcY).

[^noll]: Heltalsdivision med noll ger däremot undantaget `ArithmeticException`. 📖 [Språkspecifikationen om division](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.2).
