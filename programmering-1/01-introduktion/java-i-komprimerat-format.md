---
titel: Java i komprimerat format
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, syntax, sammanfattning]
licens: CC-BY-NC-SA-4.0
---

# Java i komprimerat format

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En kort sammanfattning av grunderna i Java. Varje exempel är ett komplett program som går att köra.

## Programmens grundstrukturer

Oavsett programmeringsspråk bygger program på ett fåtal strukturer:

- **Inmatning:** programmet får information, till exempel från tangentbordet, en sensor eller en fil.
- **Utmatning:** programmet visar ett resultat, till exempel ett tal, en text, en bild eller en motor som startar.
- **Sekvens:** instruktionerna körs en i taget, i ordning.
- **Selektion:** ett villkor avgör om vissa instruktioner körs eller hoppas över.
- **Repetition:** instruktioner upprepas, ofta med olika data varje varv.
- **Återanvändning:** instruktioner samlas i en namngiven metod som kan anropas flera gånger.

## Grundstommen till ett Javaprogram

Klassen ska ha samma namn som filen. Klassen nedan sparas alltså i `ClassName.java`. Klassnamn börjar med stor bokstav.[^main]

```java
public class ClassName {

    public static void main(String[] args) {
        // Här börjar programmet köras
    }
}
```

## Inmatning och utmatning

`Scanner` läser från tangentbordet och måste importeras. `System.out.println` skriver en rad till konsolen.

```java
import java.util.Scanner;

public class InputOutput {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Vad heter du?");
        String name = input.nextLine(); // Läser in en hel rad text
        System.out.println("Ange ett heltal och ett decimaltal:");
        int intNumber = input.nextInt(); // Läser in ett heltal
        double number = input.nextDouble(); // Läser in ett decimaltal

        System.out.println("Hej " + name);
        System.out.println("number = " + number);
        System.out.println(intNumber); // Ett ensamt tal kan skrivas ut direkt
    }
}
```

Om datorn använder svenska inställningar skriver du decimaltal med kommatecken vid inmatningen, till exempel `1,5`.[^locale]

## Kommentarer

```java
// En kommentar börjar med två snedstreck och slutar vid radslutet.

/*
 * En kommentar över flera rader börjar med snedstreck och stjärna
 * och slutar med stjärna och snedstreck.
 */

/**
 * En dokumentationskommentar (Javadoc) beskriver klassen eller metoden under.
 */
public class Comments {

    public static void main(String[] args) {
    }
}
```

## Selektion

### if-else

Exemplet är en förenklad skatteberäkning med påhittade gränser.

```java
import java.util.Scanner;

public class Tax {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Skatteberäkning");
        System.out.println("Ange din årsinkomst:");
        double salary = input.nextDouble();

        double tax;
        if (salary > 420000) {
            tax = 0.43 * salary;
        } else {
            tax = 0.31 * salary;
        }

        System.out.println("Skatt = " + tax);
    }
}
```

### if-else-if

```java
import java.util.Scanner;

public class Grade {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Ange resultatet:");
        int score = input.nextInt();

        char letter;
        if (score >= 90) {
            letter = 'A';
        } else if (score >= 80) {
            letter = 'B';
        } else if (score >= 70) {
            letter = 'C';
        } else if (score >= 60) {
            letter = 'D';
        } else if (score >= 50) {
            letter = 'E';
        } else {
            letter = 'F';
        }

        System.out.println("Betyg = " + letter);
    }
}
```

### switch

En `switch` väljer ett av flera fall utifrån ett värde. Med pilsyntax körs bara det fall som matchar.[^switch]

```java
public class WeekDay {

    public static void main(String[] args) {
        int day = 3;

        String weekDay = switch (day) {
            case 1 -> "Måndag";
            case 2 -> "Tisdag";
            case 3 -> "Onsdag";
            case 4 -> "Torsdag";
            case 5 -> "Fredag";
            case 6 -> "Lördag";
            case 7 -> "Söndag";
            default -> "Felaktig inmatning";
        };

        System.out.println(weekDay);
    }
}
```

## Felhantering med try-catch

Kod som kan orsaka ett fel (ett undantag) läggs i `try`. Om ett undantag uppstår körs det `catch`-block som matchar undantagets typ. Fånga i första hand de specifika undantag du förväntar dig.

```java
public class DivideByZero {

    public static void main(String[] args) {
        int numerator = 10;
        int denominator = 0;

        try {
            int quotient = numerator / denominator;
            System.out.println("Kvoten = " + quotient);
        } catch (ArithmeticException e) {
            System.out.println("Division med 0!");
        }
    }
}
```

Flera `catch`-block prövas uppifrån och ned. Det allmänna `Exception` ska därför stå sist.

```java
import java.util.InputMismatchException;
import java.util.Scanner;

public class Divide {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        try {
            System.out.println("Ange täljare och nämnare:");
            int numerator = input.nextInt();
            int denominator = input.nextInt();
            int quotient = numerator / denominator;
            System.out.println("Kvoten = " + quotient);
        } catch (ArithmeticException e) {
            System.out.println("Division med 0!");
        } catch (InputMismatchException e) {
            System.out.println("Felaktigt format på det inmatade talet!");
        } catch (Exception e) { // Övriga fel
            System.out.println("Något gick fel!");
        }
    }
}
```

## Repetition

### while

Villkoret prövas före varje varv. Om det är falskt från början körs loopen inte alls.

```java
public class WhileLoop {

    public static void main(String[] args) {
        int i = 1;

        while (i < 4) {
            System.out.println("Sats 1, repetition: " + i);
            System.out.println("Sats 2, repetition: " + i);
            System.out.println("Sats 3, repetition: " + i + "\n");
            i++;
        }
    }
}
```

### do-while

Villkoret prövas efter varje varv, så loopen körs minst en gång.

```java
public class DoWhileLoop {

    public static void main(String[] args) {
        int i = 1;

        do {
            System.out.println("Sats 1, repetition: " + i);
            System.out.println("Sats 2, repetition: " + i);
            System.out.println("Sats 3, repetition: " + i + "\n");
            i++;
        } while (i < 4);
    }
}
```

### for

```java
public class ForLoop {

    public static void main(String[] args) {
        int start = 0, stop = 10, step = 2;

        for (int i = start; i < stop; i += step) { // stop kommer inte med
            System.out.println("i = " + i);
        }
    }
}
```

## Array

En array har en fast storlek. Positionerna (index) börjar på 0.

```java
public class ArrayExample {

    public static void main(String[] args) {
        int[] array = new int[5]; // Skapar en array med plats för 5 heltal

        array[0] = 56; // Lägger 56 på position 0
        array[1] = 12;
        array[2] = 11;
        array[3] = 20;
        array[4] = 32;

        // Kortare alternativ: int[] array = {56, 12, 11, 20, 32};

        System.out.println(array[2]); // Skriver ut 11

        // Gå igenom hela arrayen med index
        for (int i = 0; i < array.length; i++) {
            System.out.println(array[i]);
        }

        // Gå igenom hela arrayen utan index
        for (int value : array) {
            System.out.println(value);
        }
    }
}
```

## Metoder

En metod har den här grundstrukturen (pseudokod):

```text
public static returtyp metodNamn(typ parameter1, typ parameter2, ...) {
    // Kod
    return värde;
}
```

En metod som inte returnerar något har returtypen `void` och saknar `return` med värde.

### Metod som returnerar ett värde

```java
public class SquareTest {

    public static int square(int number) {
        return number * number;
    }

    public static void main(String[] args) {
        int number = 10;
        int sqr = square(number); // sqr tilldelas returvärdet
        System.out.println(sqr);
    }
}
```

### Metod som inte returnerar något

```java
public class StarsTest {

    public static void printStars(int nrOfStars) {
        for (int i = 0; i < nrOfStars; i++) {
            System.out.print('*');
        }
    }

    public static void main(String[] args) {
        printStars(6);
    }
}
```

### Metod som anropar en annan metod

```java
import java.util.Scanner;

public class RectangleTest {

    /** Skriver ut en rad med stjärnor. */
    public static void printStars(int nrOfStars) {
        for (int i = 0; i < nrOfStars; i++) {
            System.out.print('*');
        }
    }

    /** Skriver ut en rektangel av stjärnor. */
    public static void printRectangle(int width, int height) {
        for (int i = 0; i < height; i++) {
            printStars(width);
            System.out.println(); // Radbrytning
        }
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Ange höjd och bredd på rektangeln:");
        int height = input.nextInt();
        int width = input.nextInt();

        printRectangle(width, height);
    }
}
```

## Klasser och objekt

En klass beskriver hur objekt ska se ut. Klassen `Person` sparas i `Person.java`.

```java
public class Person {
    // Instansvariabler
    private String name;
    private int age;

    /** Konstruktor */
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    /** Åtkomstmetod som ändrar åldern (set-metod) */
    public void setAge(int age) {
        this.age = age;
    }

    /** Åtkomstmetod som returnerar åldern (get-metod) */
    public int getAge() {
        return age;
    }

    public void printInfo() {
        System.out.println("Namn: " + name);
        System.out.println("Ålder: " + age);
    }
}
```

Programmet nedan sparas i `PersonTest.java` i samma mapp och skapar objekt av klassen.

```java
import java.util.Scanner;

public class PersonTest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        Person person = new Person("Henrik", 53);
        person.setAge(22); // Ändrar åldern till 22
        person.printInfo(); // Anropar metoden printInfo
        System.out.println(person.getAge()); // Skriver ut åldern

        Person[] persons = new Person[3]; // Array med plats för 3 personer

        // Läser in personer till arrayen
        for (int i = 0; i < persons.length; i++) {
            System.out.println("Namn (ett ord):");
            String name = input.next();
            System.out.println("Ålder:");
            int age = input.nextInt();
            persons[i] = new Person(name, age);
        }

        // Skriver ut alla personer
        for (Person p : persons) {
            p.printInfo();
        }
    }
}
```

## Datastrukturer

### ArrayList

En `ArrayList` är som en array som växer när du lägger till element.

```java
import java.util.ArrayList;
import java.util.Scanner;

public class ArrayListTest {
    private ArrayList<String> words = new ArrayList<>();
    private Scanner input = new Scanner(System.in);

    public void readWords() {
        String choice;
        do {
            System.out.println("Skriv ett ord:");
            words.add(input.nextLine());
            System.out.println("Avsluta med a, fortsätt med Enter.");
            choice = input.nextLine();
        } while (!choice.equalsIgnoreCase("a"));
    }

    public void printWords() {
        for (int i = 0; i < words.size(); i++) {
            System.out.println(words.get(i));
        }
    }

    public static void main(String[] args) {
        ArrayListTest test = new ArrayListTest();
        test.readWords();
        test.printWords();
    }
}
```

### HashMap

En `HashMap` lagrar par av nycklar och värden. När du skapar den anger du först nyckelns typ och sedan värdenas typ (pseudokod):

```text
HashMap<NyckelTyp, VärdeTyp> namn = new HashMap<>();
```

```java
import java.util.HashMap;

public class HashMapTest {

    public static void main(String[] args) {
        HashMap<String, String> users = new HashMap<>();

        users.put("henbyg", "Henrik Bygren");
        users.put("ewalar", "Ewa Larsson");
        users.put("piaols", "Pia Olsson");

        System.out.println(users.get("ewalar")); // Skriver ut Ewa Larsson

        // Går igenom alla nycklar
        for (String key : users.keySet()) {
            System.out.println(key + ", " + users.get(key));
        }
    }
}
```

En `HashMap` garanterar ingen ordning, så paren kan skrivas ut i en annan ordning än de lades till. 📖 [HashMap, Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashMap.html).

## Datatyper

| Typ | Java | Exempel | Anmärkning |
| --- | --- | --- | --- |
| Sträng | `String` | `String name = "Henrik";` | Text inom dubbla citattecken. |
| Tecken | `char` | `char letter = 'A';` | Ett tecken inom enkla citattecken. |
| Heltal | `int` | `int age = 53;` | |
| Decimaltal | `double` | `double length = 1.78;` | Punkt som decimaltecken i koden. |
| Sanningsvärde | `boolean` | `boolean done = false;` | `true` eller `false`. |

`String` är en klass och skrivs med stor bokstav. Övriga typer i tabellen är primitiva typer. 📖 [Primitive Data Types, The Java Tutorials](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html).

## Operatorer

### Tilldelningsoperatorer

| Operator | Beskrivning | Exempel | Motsvarar |
| --- | --- | --- | --- |
| `=` | Tilldelning | `x = 3;` | |
| `+=` | Ökar variabelns värde | `x += 4;` | `x = x + 4;` |
| `-=` | Minskar variabelns värde | `x -= 4;` | `x = x - 4;` |
| `*=` | Multiplicerar variabeln | `x *= 4;` | `x = x * 4;` |
| `/=` | Dividerar variabeln | `x /= 4;` | `x = x / 4;` |
| `++` | Ökar variabeln med 1 | `x++;` | `x = x + 1;` |
| `--` | Minskar variabeln med 1 | `x--;` | `x = x - 1;` |

### Aritmetiska operatorer

Utöver `+`, `-`, `*` och `/` för de fyra räknesätten finns:

| Operator | Beskrivning | Exempel |
| --- | --- | --- |
| `/` | Heltalsdivision när båda talen är heltal | `5 / 3` ⇒ `1` |
| `%` | Modulus, resten vid heltalsdivision | `5 % 3` ⇒ `2` |

### Jämförelseoperatorer

| Betydelse | Matematiskt tecken | Java |
| --- | :-: | :-: |
| Mindre än | < | `<` |
| Större än | > | `>` |
| Mindre än eller lika med | ≤ | `<=` |
| Större än eller lika med | ≥ | `>=` |
| Lika med | = | `==` |
| Skilt från | ≠ | `!=` |

Strängar jämförs med `equals`, till exempel `name.equals("Henrik")`, eftersom `==` jämför om det är samma objekt.

### Logiska operatorer

I exemplen är `a = true` och `b = false`.

| Operator | Beskrivning | Exempel |
| :-: | --- | --- |
| `&&` | Sant om båda villkoren är sanna. | `a && b` ⇒ `false` |
| `\|\|` | Sant om minst ett av villkoren är sant. | `a \|\| b` ⇒ `true` |
| `!` | Icke: sant om villkoret är falskt. | `!(a && b)` ⇒ `true` |

## Bli en bättre programmerare

En bra programmerare kan använda programmering för att lösa problem. Förmågan kallas *computational thinking* eller *datalogiskt tänkande*, en strategi för problemlösning som kommer från datavetenskapen. Den brukar beskrivas med fyra delar: 🌐 [BBC Bitesize](https://www.bbc.co.uk/bitesize/guides/zp92mp3/revision/1).

- **Nedbrytning:** dela upp ett komplext problem i mindre delar som går att hantera.
- **Mönsterigenkänning:** leta efter likheter mellan och inom problem.
- **Abstraktion:** fokusera på den viktiga informationen och bortse från oviktiga detaljer.
- **Algoritmer:** ta fram en steg-för-steg-lösning eller regler att följa.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Language Basics](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/index.html): Oracles genomgång av variabler, operatorer och styrsatser i Java.

[^main]: Sedan Java 25 kan ett enkelt program skrivas utan klass, med `void main()` och `IO.println`. 📖 [JEP 512](https://openjdk.org/jeps/512). Kursen använder den klassiska formen, som krävs när programmet har flera klasser.

[^locale]: `Scanner` tolkar tal enligt datorns språkinställning. Med `input.useLocale(java.util.Locale.ROOT)` gäller punkt som decimaltecken oavsett inställning. 📖 [Scanner, Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).

[^switch]: Pilsyntaxen och `switch` som uttryck finns sedan Java 14. 📖 [JEP 361](https://openjdk.org/jeps/361). Tidigare skrevs varje fall som `case 1: weekDay = "Måndag"; break;`. Utan `break` fortsätter körningen in i nästa fall.
