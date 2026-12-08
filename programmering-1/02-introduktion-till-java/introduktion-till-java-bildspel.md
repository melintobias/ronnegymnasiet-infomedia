---
titel: Programmering i Java i korthet
kurs: programmering-1
moment: 02-introduktion-till-java
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, variabler, datatyper, strängar, operatorer]
---

# Programmering i Java i korthet

_Programmering 1 · Moment 2 · Introduktion till Java · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](introduktion-till-java.md).

## Några praktiska råd

- Använd AI som ett interaktivt läromedel, inte för att skriva koden åt dig.
- Kopiera exempel, ändra i dem och se vad som händer.
- Experimentera och skapa egna program.
- Våga göra fel.
- Programmera ofta.
- Programmera i par.

## Från källkod till körning

1. Du skriver källkoden i `Hello.java`.
2. Kompilatorn översätter den till byteskod i `Hello.class`.
3. Java Virtual Machine (JVM) kör byteskoden.

Eclipse gör steg 2 och 3 åt dig när du kör programmet. Se [Introduktion till Programmering 1](../01-introduktion/introduktion-till-programmering.md#från-källkod-till-färdigt-program).

## Klass och main

Allt i ett Javaprogram ligger i en klass. Programmet börjar köras i metoden `main`. Klammerparenteserna `{ }` visar var klassen och metoden börjar och slutar.

```java
public class KlassNamn {

    public static void main(String[] args) {
        // Koden placeras här
    }
}
```

## Utmatning och inmatning

`System.out.println` skriver ut en rad i konsolen, och `Scanner` läser in det användaren skriver. Med `JOptionPane` kan programmet i stället använda dialogrutor. Se [Klasser och utskrifter](introduktion-till-java.md#klasser-och-utskrifter), [Inmatning i terminalen](introduktion-till-java.md#inmatning-i-terminalen) och [Dialogrutor och typomvandling](introduktion-till-java.md#dialogrutor-och-typomvandling).

```java
import java.util.Scanner;

public class PersonInfo {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Skriv in ditt namn:");
        String name = input.nextLine();

        System.out.println("Ange din ålder:");
        int age = input.nextInt();

        System.out.println(name + " är " + age + " år gammal.");
    }
}
```

## Primitiva datatyper

| Datatyp | Representerar | Bitar | Värden |
| --- | --- | --- | --- |
| `int` | Heltal, till exempel 0, 4 och −11 | 32 | −2³¹ till 2³¹ − 1 |
| `double` | Flyttal, till exempel 1.23453 | 64 | Ungefär ±1,8 · 10³⁰⁸ |
| `float` | Flyttal, till exempel 1.235F | 32 | Ungefär ±3,4 · 10³⁸ |
| `char` | Ett tecken (en UTF-16-kodenhet), till exempel `'A'` | 16 | 0 till 65 535 |
| `boolean` | Sanningsvärde | – | `true` eller `false`[^boolean] |

Källa: [språkspecifikationen för primitiva typer](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.2).

## Deklaration och tilldelning

```java
int age;                // Deklaration
int yearsLeft = 22;     // Deklaration och tilldelning
age = 43;               // Tilldelning
yearsLeft = 65 - age;   // yearsLeft får värdet av 65 - age
```

Värdet till höger om `=` beräknas och sparas i variabeln till vänster. Därför fungerar inte `65 - age = yearsLeft;`.

## Strängar

`String` är ingen primitiv datatyp utan en klass för text. Ett `String`-objekt innehåller en följd av tecken och har metoder för att hantera texten. Strängar sätts ihop med `+`.

```java
String firstName = "Henrik";
String surname = "Bygren";
String name = "Namn: " + surname + ", " + firstName;   // Namn: Bygren, Henrik
char thirdChar = firstName.charAt(2);                 // 'n', index börjar på 0
```

## Aritmetik

Java har de fyra räknesätten `+`, `-`, `*` och `/` samt modulus `%`, som ger resten vid heltalsdivision. Eftersom 3 går 2 hela gånger i 8 blir resten 2 (8 − 3 · 2 = 2).

```java
import java.util.Scanner;

public class IntegerArithmetic {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Mata in två heltal som ska divideras:");
        int nrOne = input.nextInt();
        int nrTwo = input.nextInt();

        int quotient = nrOne / nrTwo;
        int remainder = nrOne % nrTwo;

        System.out.println("Kvot = " + quotient + ", rest = " + remainder);
    }
}
```

Modulus är användbart vid tidsomvandlingar. Exemplet som delar upp sekunder i timmar, minuter och sekunder finns i avsnittet [Aritmetik](introduktion-till-java.md#aritmetik).

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

[^boolean]: Originalet angav 1 bit för `boolean`. Språkspecifikationen anger bara värdena, inte hur många bitar typen tar i minnet.
