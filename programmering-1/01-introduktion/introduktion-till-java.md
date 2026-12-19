---
titel: Introduktion till Java
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, variabler, inmatning, aritmetik]
licens: CC-BY-NC-SA-4.0
---

# Introduktion till Java

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Du skriver små program som läser in värden, räknar och visar resultat. Kör exemplen i Eclipse eller med kommandot `java Filnamn.java` i en terminal. Hur du skapar ett projekt och kör ett program i Eclipse står i [Kom igång med Eclipse](introduktion-till-programmering.md#kom-igång-med-eclipse). Ändra ett uttryck i taget. Försök förutsäga resultatet och kör sedan programmet igen. Programmera gärna i par och byt regelbundet vem som skriver koden. I [introduktionen](introduktion-till-programmering.md#ai-i-programmering) finns tips om hur du kan använda AI för att förstå kod och felmeddelanden.

## Klasser och utskrifter

Spara exemplet som `Hello.java`. Den publika klassen heter `Hello` och filnamnet måste ha samma stavning. Java skiljer på gemener och versaler. När programmet startar körs koden i metoden `main`. Klamrarna avgränsar klassen och metodens kodblock. Satserna som anropar `print` och `println` avslutas med semikolon.

~~~java
public class Hello {
    public static void main(String[] args) {
        System.out.print("Hej ");
        System.out.println("\"Lisa\"");
    }
}
~~~

`print` skriver ut värdet och `println` avslutar dessutom raden. Programmet skriver `Hej "Lisa"`.

| Notation | Betydelse |
| --- | --- |
| `\"` | Dubbelt citattecken inuti en sträng |
| `\'` | Apostrof, till exempel i teckenliteralen `'\''` |
| `\\` | Omvänt snedstreck |
| `\n` | Radmatning |
| `\t` | Tabulator |
| `\u0042` | Unicode-notation för `B`, som tolkas när Java läser källkoden |

Se 📖 [språkspecifikationen för literaler och escape-sekvenser](https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10).

## Inmatning i terminalen

`Scanner` finns i paketet `java.util`. Importen gör att vi kan skriva det korta klassnamnet. `System.in` är programmets standardindata, som normalt kommer från terminalen eller körfönstret i Eclipse.[^scanner]

~~~java
import java.util.Scanner;

public class PersonInfo {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in, System.getProperty("stdin.encoding"))) {
            System.out.print("Vad heter du? ");
            String name = input.nextLine();

            System.out.print("Hur gammal är du? ");
            int age = input.nextInt();

            System.out.println(name + " är " + age + " år gammal.");
        }
    }
}
~~~

`nextLine()` läser en hel rad. `nextInt()` läser nästa heltal. Skriv ett giltigt heltal när programmet frågar efter ålder. Om du senare läser en rad direkt efter `nextInt()` kan första anropet till `nextLine()` ge en tom sträng eftersom det läser resten av talets rad. 📖 [API-dokumentationen för Scanner](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Scanner.html).

## Variabler och datatyper

En deklaration anger typ och namn. `int age;` deklarerar en lokal variabel. `int age = 17;` ger den också ett startvärde. Variabeln måste ha ett värde innan den läses. Vid en senare tilldelning, till exempel `age = age + 1;`, beräknas uttrycket och värdet sparas i `age`.

| Typ | Värden |
| --- | --- |
| `boolean` | `true` eller `false`. Java anger ingen fast storlek i bitar för typen. |
| `byte`, `short`, `int`, `long` | Heltal med 8, 16, 32 respektive 64 bitar. `int` rymmer −2³¹ till 2³¹ − 1. |
| `float`, `double` | Flyttal med 32 respektive 64 bitar. För flyttalsliteraler kan du skriva till exempel `2.5F` och `2.5`. |
| `char` | En kodningsenhet i UTF-16, från 0 till 65 535. `'B'` och `66` kan båda användas för att initiera en `char`. |

Största ändliga beloppet är ungefär 3,4 · 10³⁸ för `float` och 1,8 · 10³⁰⁸ för `double`. I källkoden skrivs decimaltal med punkt. Flyttal har begränsad precision. Se 📖 [språkspecifikationen för primitiva typer](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.2).

### Strängar

`String` är en klass för text. En sträng är oföränderlig, men en variabel av typen `String` kan få en referens till en annan sträng genom tilldelning. `+` kan sätta samman strängar och även ta med tal. `charAt(2)` hämtar kodningsenheten med index 2 eftersom index börjar vid 0. Till exempel får du `'n'` ur `"Henrik".charAt(2)`. Ett tecken som 😀 består av två kodningsenheter, så `charAt` kan ge en del av ett tecken. 📖 [Språkspecifikationen om Unicode och UTF-16](https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.1).

## Dialogrutor och typomvandling

`JOptionPane.showInputDialog` läser in en sträng och returnerar `null` om användaren avbryter. `showMessageDialog` visar ett meddelande. Exemplet sätter samman för- och efternamnet när båda rutorna har besvarats.[^swing] 📖 [API-dokumentationen för JOptionPane](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/javax/swing/JOptionPane.html).

~~~java
import javax.swing.JOptionPane;
import javax.swing.SwingUtilities;

public class NameDialog {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            String firstName = JOptionPane.showInputDialog("Ange ditt förnamn.");
            if (firstName == null) {
                return;
            }

            String lastName = JOptionPane.showInputDialog("Ange ditt efternamn.");
            if (lastName == null) {
                return;
            }

            JOptionPane.showMessageDialog(null, "Namn: " + lastName + ", " + firstName);
        });
    }
}
~~~

Använd `Integer.parseInt("12")` för att läsa ett heltal ur en sträng och `Double.parseDouble("13.2")` för ett flyttal. Båda metoderna kan ge `NumberFormatException` om texten har fel format. Ett `int` kan omvandlas direkt till `double` med bibehållet värde. När ett vanligt flyttal inom `int`-typens intervall omvandlas med `(int)` kapas decimaldelen mot noll. För avrundning till närmaste heltal använder du `Math.round`, som ger ett `long` för ett `double` och avrundar halva steg mot det större heltalet.[^avrundning] 📖 [Språkspecifikationen om typomvandlingar](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1) och 📖 [API-dokumentationen för Math.round](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html#round(double)).

~~~java
public class PricePerKilo {
    public static void main(String[] args) {
        int price = Integer.parseInt("45");
        double weight = Double.parseDouble("1.2");
        double pricePerKilo = price / weight;

        System.out.println("Jämförpris: " + pricePerKilo + " kr/kg");
        System.out.println("Kapad decimaldel: " + (int) pricePerKilo);
        System.out.println("Avrundat jämförpris: " + Math.round(pricePerKilo));
    }
}
~~~

## Aritmetik

`+`, `-`, `*` och `/` betyder addition, subtraktion, multiplikation och division. Multiplikation och division har högre prioritet än addition och subtraktion. Använd parenteser när en annan beräkningsordning behövs.

När båda operanderna är heltal ger `/` ett heltal, avrundat mot noll. `double result = 5 / 3;` ger därför `1.0`. Använd `(double) 5 / 3` eller `5.0 / 3` för flyttalsdivision. Operatorn `%` ger divisionens rest. `8 / 3` är `2` och `8 % 3` är `2`. Vid heltalsdivision med noll uppstår `ArithmeticException`. 📖 [Språkspecifikationen för aritmetiska uttryck](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17).

Programmet använder division och rest för att dela upp 3 725 sekunder i timmar, minuter och sekunder. Byt antalet och testa till exempel 59, 60 och 3 600 sekunder.

~~~java
public class TimeParts {
    public static void main(String[] args) {
        int totalSeconds = 3725;
        int hours = totalSeconds / 3600;
        int secondsAfterHours = totalSeconds % 3600;
        int minutes = secondsAfterHours / 60;
        int seconds = secondsAfterHours % 60;

        System.out.printf("%d h %d min %d s%n", hours, minutes, seconds);
    }
}
~~~

Tabellen utgår på varje rad från `int number = 5;`.

| Sats | Nytt värde | Förklaring |
| --- | --- | --- |
| `number += 10;` | 15 | Adderar 10 |
| `number -= 10;` | −5 | Subtraherar 10 |
| `number *= 3;` | 15 | Multiplicerar med 3 |
| `number /= 2;` | 2 | Dividerar med 2 |
| `number %= 2;` | 1 | Sparar resten vid division med 2 |
| `number++;` | 6 | Ökar med 1 |
| `number--;` | 4 | Minskar med 1 |

### Exempel: heltalskvot och rest

Mata in två heltal, till exempel 8 och 3. Programmet visar kvoten 2 och resten 2. Den första inmatningen är täljaren och den andra är nämnaren.

~~~java
import java.util.Scanner;

public class IntegerArithmetic {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.print("Ange täljare och nämnare: ");
            int numerator = input.nextInt();
            int denominator = input.nextInt();

            if (denominator == 0) {
                System.out.println("Nämnaren får inte vara noll.");
                return;
            }

            System.out.println("Kvot: " + numerator / denominator);
            System.out.println("Rest: " + numerator % denominator);
        }
    }
}
~~~

### Talområde och precision

Datorn lagrar varje tal med ett bestämt antal bitar. Därför finns det gränser för vilka tal ett program kan räkna med.

~~~java
public class NumberLimits {
    public static void main(String[] args) {
        int max = Integer.MAX_VALUE;
        System.out.println(max);
        System.out.println(max + 1);
        System.out.println((long) max + 1);

        System.out.println(0.1 + 0.2);
        System.out.println(0.1 + 0.2 == 0.3);
    }
}
~~~

```text
2147483647
-2147483648
2147483648
0.30000000000000004
false
```

- **Heltal har ett begränsat talområde.** När resultatet inte ryms i en `int` blir det *overflow*, och svaret blir fel utan att programmet varnar. Adderar du 1 till det största värdet får du till exempel det minsta. Använd `long` när talen kan bli större än drygt 2 miljarder. Minst ett av talen måste vara `long` redan när beräkningen görs, som i `(long) max + 1`.[^addexact]
- **Flyttal har begränsad precision.** Talet 0,1 går inte att skriva exakt med ettor och nollor, ungefär som 1/3 inte går att skriva exakt med decimaler. Små avrundningsfel kan därför synas i resultatet. Jämför inte flyttal med `==`, och räkna pengar i hela ören med heltal.[^bigdecimal]

Gränserna kan få stora följder. År 1996 förstördes raketen Ariane 5 under sin första flygning. Ett program försökte omvandla ett 64-bitars flyttal till ett 16-bitars heltal, men talet var för stort. 🌐 [Haverikommissionens rapport](https://people.eecs.berkeley.edu/~demmel/ma221_Fall04/ariane5rep.html).

## Läsbar kod

- Ge variabler namn som förklarar vad de innehåller, till exempel `totalSeconds`. Klassnamn börjar normalt med versal, som `TimeParts`. Variabel- och metodnamn börjar normalt med gemen, som `pricePerKilo`. Sammanfogade ord markeras med versal.
- Använd konsekventa indrag. I exemplen har varje nivå fyra mellanslag. Använd en tomrad där koden går över till en ny del av beräkningen.
- Kommentera varför koden gör något om syftet behöver förklaras. `//` inleder en radkommentar och `/* ... */` avgränsar en blockkommentar. 📖 [Språkspecifikationen om kommentarer](https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.7).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Java i komprimerat format](java-i-komprimerat-format.md) sammanfattar Java med fler körbara exempel.

### Externa resurser

- 📖 [Unicodes teckentabeller](https://www.unicode.org/charts/) visar vilka kodpunkter som motsvarar olika tecken.

[^scanner]: Resurshanteringen med `try (...)` stänger läsaren vid blockets slut. Det passar här eftersom programmet har läst färdigt från standardindata. Kodningen anges uttryckligen enligt API-dokumentationens exempel.
[^swing]: `SwingUtilities.invokeLater` kör dialogkoden på Swings händelsetråd. 📖 [Oracle om händelsetråden](https://docs.oracle.com/javase/tutorial/uiswing/concurrency/dispatch.html).
[^avrundning]: Att addera 0,5 och omvandla till `int` fungerar bara för positiva tal. Metoden ger till exempel −12 för −12,78. `Math.round(-12.78)` ger −13.
[^addexact]: `Math.addExact` adderar två heltal och kastar `ArithmeticException` vid overflow i stället för att ge fel svar. 📖 [API-dokumentationen för Math.addExact](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html#addExact(int,int)).
[^bigdecimal]: Klassen `BigDecimal` räknar exakt med decimaltal och används ofta för pengar i större program. 📖 [API-dokumentationen för BigDecimal](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html).
