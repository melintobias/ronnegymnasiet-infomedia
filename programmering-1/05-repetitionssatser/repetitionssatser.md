---
titel: Repetitionssatser
kurs: programmering-1
moment: 05-repetitionssatser
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, iteration, while, do-while, for]
---

# Repetitionssatser

_Programmering 1 · Moment 5 · Repetitionssatser · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Repetitionssatser utför iterationer, det vill säga upprepningar. Avsnittet handlar om hur samma kod kan köras flera gånger med små förändringar. Repetitionssatser kallas också slingor eller, på engelska, loopar.**

**Ska ett program läsa in tusen uppgifter skulle det behövas minst tusen rader kod. Dessutom kanske en annan användare bara vill mata in några få värden. Med repetitionssatser löser du det med några få rader kod.**

Genomgången tar upp tre repetitionssatser:

- `while`-satsen
- `do-while`-satsen
- `for`-satsen

Alla repetitionssatser har samma grundstruktur:

- Ett villkor anger hur länge koden ska upprepas. Satserna upprepas tills villkoret är falskt, `false`.
- Satserna som ska upprepas står i satsens kodblock, `{ ... }`.

**Exempel med while-satsen**

```text
while (villkor) {
    sats 1;
    sats 2;
    sats 3;
}
```

```mermaid
flowchart TD
    villkor{Villkor} -- true --> s1[Sats 1]
    s1 --> s2[Sats 2]
    s2 --> s3[Sats 3]
    s3 --> villkor
    villkor -- false --> fortsatt([Programmet fortsätter])
```

Först prövas villkoret. Är det sant körs satserna 1–3. Sedan prövas villkoret igen, och är det fortfarande sant körs satserna 1–3 en gång till. Så fortsätter det tills villkoret är falskt. Då fortsätter programmet med satserna efter kodblocket.

Tänk på att en variabel bara är synlig i det kodblock där den deklareras, dess *räckvidd* (scope). En variabel som deklareras i `while`-satsens kodblock kan alltså inte användas utanför blocket.

## while-satsen

`while`-satsen passar bäst när du inte i förväg vet hur många gånger kodblocket ska upprepas.

`while`-satsen påminner mycket om `if`-satsen. Skillnaden är att `if`-satsen kör koden en gång om villkoret är sant, medan `while`-satsen upprepar koden tills villkoret är falskt.

#### Exempel: tre varv

Ett enkelt exempel på hur `while`-satsen fungerar:

```java
public class WhileTest {

    public static void main(String[] args) {
        int i = 1;

        while (i < 4) {
            System.out.println("Sats 1, varv " + i);
            System.out.println("Sats 2, varv " + i);
            System.out.println("Sats 3, varv " + i + "\n");
            i++;
        }
    }
}
```

Programmet skriver ut:

```text
Sats 1, varv 1
Sats 2, varv 1
Sats 3, varv 1

Sats 1, varv 2
Sats 2, varv 2
Sats 3, varv 2

Sats 1, varv 3
Sats 2, varv 3
Sats 3, varv 3

```

Variabeln `i` är viktig. Om du glömmer att öka `i` med 1 blir villkoret aldrig falskt. Programmet kommer då aldrig ur slingan och hänger sig. Det kallas en *oändlig slinga*.

#### Exempel: ränta

Programmet räknar ut hur många år det tar för ett belopp att växa till en miljon kronor på ett konto med 8 procents ränta.

Beloppet efter ett år beräknas så här:

```java
balance = balance * 1.08;
// eller
balance *= 1.08;
```

`while`-satsen ska upprepas så länge beloppet, `balance`, är under en miljon. I varje varv beräknas ett nytt belopp, och antalet år, `years`, ökar med 1.

```java
while (balance < 1_000_000) {
    balance *= 1.08;
    years++;
}
```

Hela programmet:[^understreck]

```java
import java.util.Scanner;

public class Interest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int years = 0;

        System.out.print("Ange belopp: ");
        double balance = input.nextDouble();

        while (balance < 1_000_000) {
            balance *= 1.08;
            years++;
        }

        System.out.println("Det tar " + years + " år");
    }
}
```

Ändra programmet så att du kan pröva

- hur många år det tar att överskrida en miljon kronor med olika räntesatser och belopp.
- hur stort beloppet blir efter tio år med ett visst startbelopp och en viss räntesats.

## do-while-satsen

`do-while`-satsen används när koden ska köras minst en gång. `while`-satsen behöver inte köra kodblocket alls, nämligen om villkoret är falskt redan första gången det prövas.

I [exemplet med ränta](#exempel-ränta) kan du se det genom att mata in ett belopp som är 1 000 000 eller mer.

Så här ser `do-while`-satsen ut. Lägg märke till semikolonet efter villkoret.

```text
do {
    sats 1;
    sats 2;
    sats 3;
} while (villkor);
```

Eftersom villkoret kommer sist körs de tre satserna minst en gång.

`do-while`-satsen passar när användaren ska kunna välja att fortsätta eller avsluta, till exempel vid inmatning av ett okänt antal värden eller runt en meny.

#### Exempel: summera tal

Programmet läser in ett antal heltal i en array och skriver sedan ut summan av talen.

Programmet har tre delar:

1. Variablerna deklareras och användaren får information.
2. Talen läses in i en `do-while`-slinga.
3. Summan beräknas i en `while`-slinga.

Inläsningen, där användaren väljer om hen ska fortsätta eller avsluta, kan se ut så här:

```java
do {
    ...
    System.out.print("\nVill du fortsätta (j/n)? ");
    choice = input.next().charAt(0);
} while (choice == 'j' || choice == 'J');
```

Lägg märke till att variabeln `choice` är av typen `char`.

Hela programmet. Villkoret `i < numbers.length` hindrar att användaren matar in fler tal än det finns plats för i arrayen.

```java
import java.util.Scanner;

public class DoWhileTest {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        char choice;
        int[] numbers = new int[100];
        int i = 0;

        System.out.println("Mata in ett antal heltal");
        do {
            System.out.print("Tal " + (i + 1) + ": ");
            numbers[i] = input.nextInt();
            i++;

            System.out.print("\nVill du fortsätta (j/n)? ");
            choice = input.next().charAt(0);
        } while ((choice == 'j' || choice == 'J') && i < numbers.length);

        int size = i;
        i = 0;
        int sum = 0;
        while (i < size) {
            sum += numbers[i];
            i++;
        }

        System.out.println("Summan = " + sum);
    }
}
```

#### Exempel: bankkonto

Exemplet är ett bankprogram med en meny. Programmet ska hantera:

- insättning
- uttag
- visa saldo
- visa historik
- avsluta

Programmets grundstruktur:[^switch]

```java
import java.util.Scanner;

public class BankAccount {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int choice;
        double balance = 0;
        double amount;
        double[] history = new double[100];
        int postNr = 0;

        do {
            System.out.println("VÄLJ ETT ALTERNATIV");
            System.out.println("[1] Insättning");
            System.out.println("[2] Uttag");
            System.out.println("[3] Saldo");
            System.out.println("[4] Visa historik");
            System.out.println("[5] Avsluta");
            choice = input.nextInt();

            switch (choice) {
                case 1 -> {
                    // Insättning
                }
                case 2 -> {
                    // Uttag
                }
                case 3 -> {
                    // Visa saldo
                }
                case 4 -> {
                    // Visa historik
                }
                case 5 -> {
                    // Avsluta, gör ingenting
                }
                default -> System.out.println("Felaktigt val (" + choice + ")!");
            }
        } while (choice != 5);
    }
}
```

Här är koden för de olika fallen i `switch`-satsen.

- **case 1**

  ```java
  System.out.println("Hur mycket ska sättas in?");
  amount = input.nextDouble();
  balance += amount;
  history[postNr] = amount;
  postNr++;
  ```

- **case 2**

  ```java
  System.out.println("Hur mycket ska tas ut?");
  amount = input.nextDouble();
  balance -= amount;
  history[postNr] = -amount;
  postNr++;
  ```

- **case 3**

  ```java
  System.out.println("Saldo: " + balance);
  ```

- **case 4**

  ```java
  int i = 0;
  double tempBalance = 0;
  while (i < postNr) {
      tempBalance += history[i];
      if (history[i] > 0) {
          System.out.print(history[i] + "\t\t\t\t");
      } else {
          System.out.print("\t\t" + history[i] + "\t\t");
      }
      System.out.println(tempBalance);
      i++;
  }
  ```

- **case 5**

  Ingen kod.

Koden under `case 4` går att skriva bättre med en `for`-sats. Det får du göra i en uppgift.

## for-satsen

`for`-satsens huvud har tre delar:

```text
for (initiera räknare; villkor; ändra räknare) {
    sats;
    sats;
}
```

1. Den första delen körs bara en gång, före första varvet, och ger räknaren ett startvärde.
2. Den andra delen är villkoret som anger hur länge satserna ska upprepas.
3. Den tredje delen körs efter varje varv, innan villkoret prövas igen. Oftast räknar den upp eller ned räknaren från den första delen.

När ska du använda `for`-satsen?

- När antalet varv är känt i förväg används oftast `for`-satsen, även om `while` också fungerar.
- När en räknare ska räknas upp eller ned för att hålla reda på antalet varv blir koden tydligare med `for`-satsen.
- När du ska gå igenom en array är `for`-satsen praktisk. Arrayens index börjar på 0 och ökar med 1 för varje element.

`for`-satsen är enklast att förklara genom att jämföra den med `while`-satsen. De två satserna nedan gör samma sak.

```text
for (initiera räknare; villkor; ändra räknare) {
    sats;
}
```

```text
initiera räknare;
while (villkor) {
    sats;
    ändra räknare;
}
```

#### Exempel: 0 till 9

Kodsnuttarna gör samma sak och skriver ut talen 0 till 9.

```java
for (int i = 0; i < 10; i++) {
    System.out.print(i + "\t");
}
```

```java
int i = 0;
while (i < 10) {
    System.out.print(i + "\t");
    i++;
}
```

#### Exempel: jämna tal

Räknaren kan ändras med mer än 1 i taget. Programmet skriver ut alla jämna tal från och med 2 till och med 10.

```java
public class EvenNumbers {

    public static void main(String[] args) {
        for (int i = 2; i <= 10; i += 2) {
            System.out.print(i + "\t");
        }
    }
}
```

#### Exempel: nedräkning

Exemplet visar en räknare som räknar ned. Programmet skriver ut talen 10 till 1.

```java
public class Countdown {

    public static void main(String[] args) {
        for (int i = 10; i > 0; i--) {
            System.out.print(i + "\t");
        }
    }
}
```

Villkoret kan lika gärna skrivas `i >= 1`.

#### Exempel: summera en array

Programmen gör samma sak och summerar talen i en array.

**Med for-satsen**

```java
public class ForSum {

    public static void main(String[] args) {
        int[] numbers = {3, 5, 6, 2, 10, 7};
        int sum = 0;

        for (int i = 0; i < numbers.length; i++) {
            sum += numbers[i];
        }

        System.out.println("Summan = " + sum);
    }
}
```

**Med while-satsen**

```java
public class WhileSum {

    public static void main(String[] args) {
        int[] numbers = {3, 5, 6, 2, 10, 7};
        int sum = 0;

        int i = 0;
        while (i < numbers.length) {
            sum += numbers[i];
            i++;
        }

        System.out.println("Summan = " + sum);
    }
}
```

#### Exempel: läs in och summera en array

När användaren först anger antalet heltal kan programmet skapa en array med rätt längd. Den första slingan fyller arrayen och den andra summerar värdena.

~~~java
import java.util.Scanner;

public class InputSum {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.print("Hur många heltal vill du mata in? ");
            int count = input.nextInt();
            if (count < 0) {
                System.out.println("Ange ett antal som är minst noll.");
                return;
            }

            int[] numbers = new int[count];
            for (int i = 0; i < numbers.length; i++) {
                System.out.print("Tal " + (i + 1) + ": ");
                numbers[i] = input.nextInt();
            }

            long sum = 0;
            for (int number : numbers) {
                sum += number;
            }
            System.out.println("Summan = " + sum);
        }
    }
}
~~~

### Nästlade for-satser

Ibland används en `for`-sats inuti en annan `for`-sats. De kallas då *nästlade*.

#### Exempel: rektangel

Programmet skriver ut en fylld rektangel av stjärnor. Användaren matar in rektangelns höjd och bredd.

```java
import java.util.Scanner;

public class RectanglePrint {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Mata in höjden:");
        int height = input.nextInt();
        System.out.println("Mata in bredden:");
        int width = input.nextInt();

        for (int i = 0; i < height; i++) {
            for (int j = 0; j < width; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

Så fungerar de nästlade slingorna:

- Den inre `for`-slingan skriver ut `width` stjärnor, alltså en rad.

  ```java
  for (int j = 0; j < width; j++) {
      System.out.print("*");
  }
  ```

- Sedan skrivs en radbrytning ut, så att nästa rad hamnar under.

  ```java
  System.out.println();
  ```

- Den yttre `for`-slingan upprepar det `height` gånger. Den bestämmer alltså antalet rader, rektangelns höjd.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: The while and do-while Statements](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/while.html) och 📖 [The for Statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/for.html): Oracles genomgång av repetitionssatserna.

[^understreck]: Understrecken i `1_000_000` gör stora tal lättare att läsa och påverkar inte värdet. De är tillåtna sedan Java 7. Originalet skrev `1000000`. 📖 [The Java Tutorials: Primitive Data Types](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html).

[^switch]: Exemplet använder `switch` med pilar, som finns sedan Java 14 (📖 [JEP 361](https://openjdk.org/jeps/361)). Originalet använde den äldre formen med `case 1:` och `break;`. Se [switch-satsen](../03-selektioner-och-felhantering/selektioner-och-felhantering.md#switch-satsen).
