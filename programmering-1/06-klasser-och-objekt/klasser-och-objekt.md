---
titel: Klasser och objekt
kurs: programmering-1
moment: 06-klasser-och-objekt
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, klasser, objekt, konstruktor, inkapsling, static, arv, klassdiagram, ev3dev]
licens: CC-BY-NC-SA-4.0
---

# Klasser och objekt

_Programmering 1 · Moment 6 · Klasser och objekt · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**Java är ett objektorienterat språk. Det innebär att programmen arbetar med objekt. Ett objekt skapas utifrån en klass. Java har många färdiga klasser, och flera av dem har du redan använt. Du kan också skapa egna klasser, vilket det här momentet tar upp. När du använder ett objekt anropar du dess metoder.**

Några exempel och uppgifter bygger på LEGO Mindstorms EV3. Följ i så fall guiden [ev3dev med LEGO Mindstorms EV3](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md): ⭐ [förbered Java och ev3dev](../../extra/java/ev3dev.md) och [bygg en modifierad TRACK3R](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md#bygg-en-modifierad-track3r). Du kan tillgodogöra dig momentet även utan LEGO Mindstorms.

Exempel som du bör testa själv är markerade med 🛠️.

## Från klass till objekt

> Ett **objekt** är en instans av en klass. En **referens** är en variabel som innehåller adressen till objektet i minnet. Genom referensen når du objektets publika medlemmar.

### Skapa ett objekt av klassen JFrame

#### Exempel: ett fönster

Klassen `JFrame` hanterar ett fönster. Först deklareras en **referens** till ett `JFrame`-objekt. Här heter referensen `window`.

```java
JFrame window;
```

Objektet skapas med `new Klassnamn()`:

```java
window = new JFrame();
```

Man säger att en **instans av klassen** `JFrame` har skapats.

Deklarationen och instansieringen kan också skrivas på en rad:

```java
JFrame window = new JFrame();
```

Nu kan programmet använda objektet som `window` refererar till genom att anropa dess **metoder**. En metod anropas med `referens.metod(parametrar)`.

Metoden `setVisible` visar eller döljer fönstret beroende på vilket värde du skickar med. Metoden `setSize` anger fönstrets storlek i bildpunkter.

```java
window.setSize(400, 300);
window.setVisible(true);
```

Hela programmet:[^jframe]

```java
import javax.swing.JFrame;

public class KlassTillObjekt1 {

    public static void main(String[] args) {
        JFrame window = new JFrame();
        window.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        window.setSize(400, 300);
        window.setVisible(true);
    }
}
```

Raden med `setDefaultCloseOperation` gör att programmet avslutas när du stänger fönstret.

Resultatet:

![Ett tomt fönster, 400 gånger 300 bildpunkter.](../.img/06-klasser-och-objekt/klasser-och-objekt-fonster.png)

Vilka metoder ett objekt har står i 📖 [Javas API-dokumentation](https://docs.oracle.com/en/java/javase/25/docs/api/index.html), till exempel för 📖 [JFrame](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/javax/swing/JFrame.html).

### Svart låda

När du använder objekt av Javas inbyggda klasser förutsätter du att de fungerar. När du anropar en metod räknar du med att få ett resultat. Klasserna döljer mängder av kod som du slipper se. Tänk om du hade behövt skriva all kod för att skapa ett fönster själv. Klassen `JFrame` gör programmeringen enklare, så att du kan lägga kraften på vad programmet ska göra.

Ett objekt fungerar alltså som en svart låda. Vad den innehåller är mindre viktigt. Det viktiga är att den gör det klassen lovar. Fönstret ovan är en sådan låda: du skickar in storleken med `setSize(400, 300)` och `true` med `setVisible`, och ut kommer ett fönster på skärmen.

### Färdiga klasser för LEGO Mindstorms

Avsnittet kräver en LEGO Mindstorms EV3 med ev3dev. Se [ev3dev med LEGO Mindstorms EV3](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md).

Med klassen `Ev3.Motor` styr du LEGO:s motorer. Några av metoderna:

| Metod | Beskrivning |
| --- | --- |
| `void forward()` | Motorn roterar framåt tills `stop()` anropas. |
| `void backward()` | Motorn roterar bakåt tills `stop()` anropas. |
| `void rotate(int angle)` | Motorn roterar det angivna antalet grader. Ett negativt värde ger rotation bakåt. Metoden väntar tills rotationen är klar. |
| `void stop()` | Stannar motorn. |
| `void waitComplete()` | Väntar tills den pågående motorrörelsen är klar. |

Fler metoder finns i 💻 [Ev3.java](../../extra/java/kod/ev3dev/Ev3.java).

#### Exempel: kör och sväng 🛠️

Roboten ska

- köra rakt fram i 3 sekunder (3 000 ms),
- stanna,
- vrida höger hjul 360° framåt,
- vrida vänster hjul 360° bakåt
- och sedan avsluta programmet.

I exemplet är motorerna kopplade till portarna B och C på EV3:an. När du skapar ett motorobjekt anger du vilken port motorn är kopplad till:

```java
Ev3.Motor leftMotor = new Ev3.Motor("B");
```

Motorerna börjar rotera när du anropar `forward()`:

```java
rightMotor.forward();
leftMotor.forward();
```

Programmet behöver ofta pausa en stund. Det gör du med:

```text
Ev3.pause(tid i ms);
```

Hela programmet:[^lejos]

```java
public class RobotExempel {
    public static void main(String[] args) {
        // Kontrollera att vänster motor sitter på B och höger på C.
        try (Ev3.Motor leftMotor = new Ev3.Motor("B");
                Ev3.Motor rightMotor = new Ev3.Motor("C")) {
            // Kör framåt med båda motorerna.
            leftMotor.forward();
            rightMotor.forward();
            // Vänta tre sekunder och bromsa sedan båda hjulen.
            Ev3.pause(3000);
            leftMotor.stop();
            rightMotor.stop();
            // Vrid höger hjul 360° framåt och vänster hjul 360° bakåt.
            rightMotor.rotate(360);
            leftMotor.rotate(-360);
        }
    }
}
```

Testa och ändra programmet.

## Skillnad mellan klass och objekt

> En **klass** är en beskrivning, som en ritning. Ett **objekt** är det verkliga som har skapats efter ritningen.

LEGO:s 🌐 [bygginstruktion för TRACK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf) är ritningen, alltså klassen. Robotarna nedan är byggda efter ritningen. De är objekten.

![Två likadana LEGO-robotar av modellen TRACK3R, byggda efter samma instruktion.](../.img/06-klasser-och-objekt/klasser-och-objekt-robotar.png)

Du kan skapa flera **instanser** av samma klass, precis som på bilden. Referenserna måste då ha olika namn. Med fönsterexemplet kan du skapa två objekt av klassen `JFrame`:

```java
JFrame windowOne = new JFrame();
JFrame windowTwo = new JFrame();
```

Objekten är **lika** men **inte samma**. `windowOne` och `windowTwo` är helt skilda från varandra.

## Skapa egna klasser

Varje program du har skrivit är egentligen en klass, men du har aldrig skapat något objekt av den. Att det ändå fungerar kan verka märkligt. Det förklaras senare i momentet.

### Synlighet: public och private

> Före varje deklaration utanför metoderna står nyckelordet **`public`** eller **`private`**. De anger synlighet. Det som är `public` kan användas utanför klassen, till exempel av kod som har en referens till ett objekt. Det som är `private` kan bara användas inuti klassen, i den svarta lådan.

### En enkel klass

Den första klassen innehåller en metod och två variabler. Variablerna kallas **instansvariabler**, **attribut** eller **medlemsvariabler**. Kärt barn har många namn.

#### Exempel: klassen Person

Klassen beskriver en person med två egenskaper, namn och ålder.

1. Skapa ett nytt projekt.
2. Skapa en klass med namnet `Person`, utan `main`-metod.

**Person.java**

```java
public class Person {
    public String name;
    public int age;

    public void printInfo() {
        System.out.println("Namn: " + name);
        System.out.println("Ålder: " + age);
    }
}
```

3. Skapa en klass med namnet `PersonTest` i samma projekt.
4. Klassen ska ha metoden `public static void main(String[] args)`.

`PersonTest` testar klassen `Person`. Den skapar två personer och anger namn och ålder. Sedan anropar den `printInfo()` för båda objekten.

**PersonTest.java**

```java
public class PersonTest {

    public static void main(String[] args) {
        // Skapar två instanser av klassen Person med referenserna person1 och person2
        Person person1 = new Person();
        Person person2 = new Person();

        person1.name = "Henrik Bygren";
        person1.age = 52;
        person2.name = "Ewa Larsson";
        person2.age = 32;

        person1.printInfo();
        person2.printInfo();
    }
}
```

På raderna

```java
Person person1 = new Person();
Person person2 = new Person();
```

skapas två objekt i minnet, och `person1` och `person2` är **referenser** till dem. Instansvariablerna har samma namn i båda objekten, men de är olika variabler med olika innehåll.

```mermaid
flowchart LR
    klass["Klass: Person<br/>Instansvariabler: name och age<br/>Metod: printInfo()"]
    subgraph minne[Objekt i minnet]
        ett["name: Henrik Bygren<br/>age: 52<br/>printInfo()"]
        tva["name: Ewa Larsson<br/>age: 32<br/>printInfo()"]
    end
    klass -->|person1| ett
    klass -->|person2| tva
```

### Konstruktorn

När du skapade ett motorobjekt i [exemplet med roboten](#exempel-kör-och-sväng-️) skickade du med vilken port motorn är kopplad till. Det du skickar med går till klassens konstruktor.

```java
Ev3.Motor leftMotor = new Ev3.Motor("B");
```

> **Konstruktorn** körs när en instans av klassen skapas.

En konstruktor har samma namn som klassen och ingen returtyp, inte ens `void`. Om klassen saknar konstruktor skapar Java en tom konstruktor utan parametrar. För klassen `Person` ser den ut så här, men den syns inte i koden:

```java
public Person() { }
```

#### Exempel: konstruktor med parametrar

Klassen `Person` ska förbättras. Det är lämpligt att ange namn och ålder när en person skapas. Nu måste du först skapa objektet och sedan ge det namn och ålder. Det löser en konstruktor med två parametrar, en för namnet och en för åldern.

```java
public class Person {
    public String name;
    public int age;

    /** Konstruktor */
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public void printInfo() {
        System.out.println("Namn: " + name);
        System.out.println("Ålder: " + age);
    }
}
```

Lägg märke till nyckelordet `this`. Instansvariablerna och konstruktorns parametrar har samma namn, och `this` skiljer dem åt.

> Nyckelordet **`this`** refererar till den aktuella instansen av klassen.

Testprogrammet kan se ut så här:

```java
public class PersonTest {

    public static void main(String[] args) {
        // Skapar två instanser av klassen Person med referenserna person1 och person2
        Person person1 = new Person("Henrik Bygren", 52);
        Person person2 = new Person("Ewa Larsson", 32);

        person1.printInfo();
        person2.printInfo();
    }
}
```

### Åtkomstmetoder: set- och get-metoder

Ett objekt kan ses som en svart låda. Får kod utanför lådan ändra instansvariablerna direkt kan den ge dem felaktiga värden, till exempel en negativ ålder. Därför skyddar man oftast instansvariablerna med nyckelordet **`private`**. Det kallas *inkapsling*.

> För att ge åtkomst till privata instansvariabler skapar du metoder för det. De kallas **åtkomstmetoder**.

#### Exempel: privata instansvariabler

Instansvariablerna i `Person` skyddas med `private`. Samtidigt skapas åtkomstmetoder för `age`.

```java
public class Person {
    private String name;
    private int age;

    /** Konstruktor */
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    /** Åtkomstmetod, set-metod */
    public void setAge(int age) {
        this.age = age;
    }

    /** Åtkomstmetod, get-metod */
    public int getAge() {
        return age;
    }

    public void printInfo() {
        System.out.println("Namn: " + name);
        System.out.println("Ålder: " + age);
    }
}
```

Eftersom `age` är `private` går det inte längre att skriva:

```java
person1.age = 52;
System.out.println(person1.age);
```

I stället skriver du:

```java
person1.setAge(33);
System.out.println(person1.getAge());
```

Gör egna tester med klassen `PersonTest`.

## Klassmetoder och klassvariabler

Två frågor återstår:

- Varför kan man anropa metoder utan att skapa ett objekt?
- Varför kan ett program startas från en klass?

### Varför kan man anropa metoder utan att skapa ett objekt?

En klass är en ritning till ett objekt, så det borde inte gå. Med klassen `Person` går det inte heller. Men i [exemplet med roboten](#exempel-kör-och-sväng-️) skrev vi

```java
Ev3.pause(3000);
```

för att pausa programmet. `Ev3` är en klass och `pause` en metod i klassen. I 💻 [Ev3.java](../../extra/java/kod/ev3dev/Ev3.java) deklareras metoden så här:

```java
public static void pause(long millis)
```

Lägg märke till nyckelordet `static`.

> Medlemmar som deklareras med **`static`** nås via klassens namn. Det behövs ingen instans av klassen. Medlemmarna delas av alla instanser och kallas **klassmetoder** och **klassvariabler**.

Svaret på den första frågan är alltså att det går när metoden eller variabeln är deklarerad med `static`. Det används ofta i hjälpklasser som `Math`. Några av klassmetoderna i `Math`:

| Anrop | Returnerar |
| --- | --- |
| `Math.pow(2, 3)` | 2³ = 8,0 |
| `Math.sqrt(16)` | kvadratroten ur 16, 4,0 |
| `Math.abs(-5)` | absolutbeloppet av −5, 5 |
| `Math.max(3, 7)` | det största av talen, 7 |

Alla metoder i `Math` finns i 📖 [API-dokumentationen för Math](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html).

### Varför kan ett program startas från en klass?

Ett körbart Javaprogram har en klass med metoden `public static void main(String[] args)`. Eftersom metoden är `static` behöver ingen instans av klassen skapas för att anropa den. När JVM startar programmet letar den upp `main` i klassen och kör den.

Dina program har alltså fungerat tack vare `main` och att alla dina egna metoder har varit deklarerade med `static`.

För att arbeta mer objektorienterat kan du skapa en instans av klassen i `main` och anropa en vanlig metod på objektet. Metoderna behöver då inte vara `static`.[^konstruktor]

#### Exempel: två varianter

Två varianter av en klass som kvadrerar heltal.

**Med klassmetod**

```java
public class SquareCalc {

    public static int square(int a) {
        return a * a;
    }

    public static void main(String[] args) {
        int x = 5;
        System.out.println("Kvadraten av " + x + " = " + square(x));
    }
}
```

**Med objekt**

```java
public class SquareCalc {

    public int square(int a) {
        return a * a;
    }

    public void run() {
        int x = 5;
        System.out.println("Kvadraten av " + x + " = " + square(x));
    }

    public static void main(String[] args) {
        new SquareCalc().run();
    }
}
```

I `main` skapas en instans av klassen, och metoden `run` anropas direkt på objektet. Metoderna behöver inte vara `static`.

#### Exempel: klassvariabel

Klassen `Account` beskriver ett bankkonto. Klassvariabeln `accountCount` håller reda på hur många konton som har skapats. Variabeln delas av alla objekt och ökar med 1 varje gång ett konto skapas. Den används också för att ge varje konto ett unikt kontonummer.

**Account.java**

```java
public class Account {
    private double balance;
    private int accountNr;
    private String ssn;
    private String name;
    private static int accountCount = 0; // Delas av alla konton

    public Account(String ssn, String name) {
        this.ssn = ssn;
        this.name = name;
        balance = 0;
        accountCount++;
        accountNr = 1000 + accountCount;
    }

    public void withdrawal(double amount) {
        if (balance >= amount) {
            balance -= amount;
        }
    }

    public void deposit(double amount) {
        balance += amount;
    }

    public double getBalance() {
        return balance;
    }

    public String getSsn() {
        return ssn;
    }

    public String getName() {
        return name;
    }

    public int getAccountNr() {
        return accountNr;
    }
}
```

**AccountTest.java**

```java
public class AccountTest {

    public void run() {
        Account accountOne = new Account("920317-XXXX", "Lina Karlsson");
        Account accountTwo = new Account("970204-XXXX", "Per Johansson");

        accountOne.deposit(3400);
        System.out.println("Saldo (1) = " + accountOne.getBalance());
        accountOne.withdrawal(340);
        System.out.println("Saldo (1) = " + accountOne.getBalance());

        System.out.println("Kontonr (1) = " + accountOne.getAccountNr());
        System.out.println("Kontonr (2) = " + accountTwo.getAccountNr());
    }

    public static void main(String[] args) {
        new AccountTest().run();
    }
}
```

## Lite om arv

För att förstå nästa moment behöver du känna till begreppet arv. Arv behandlas mer i Programmering nivå 2.

> En klass kan **ärva** instansvariabler och metoder från en annan klass. I Java anger nyckelordet **`extends`** att en klass ärver från en annan.

#### Exempel: ett eget fönster

Klassen `MyWin` ärver från `JFrame`. Då *är* `MyWin` en `JFrame`, och du kan bygga vidare på den så att den passar dina syften.

**MyWin.java**

```java
import java.awt.Color;
import java.awt.Graphics;

import javax.swing.JFrame;

@SuppressWarnings("serial") // Fönstret sparas aldrig till fil
public class MyWin extends JFrame {

    public void showWindow() {
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setSize(400, 300);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        super.paint(g);
        g.setColor(Color.BLACK);
        g.fillRect(10, 30, 100, 100);
    }

    public static void main(String[] args) {
        new MyWin().showWindow();
    }
}
```

Jämför med [exemplet med ett fönster](#exempel-ett-fönster).

I metoden `showWindow` kan `MyWin` anropa `setSize` och `setVisible` utan referens eftersom metoderna finns i klassen `JFrame`. De tillhör nu också `MyWin`, även om de inte syns i koden.

Metoden `paint` är speciell. Systemet anropar den när fönstret behöver ritas om. Raden `@Override` visar att metoden ersätter en metod med samma namn i `JFrame`.[^paint]

## Klassdiagram

Syftet med avsnittet är framför allt att du ska kunna tolka klassdiagram.

> Ett **klassdiagram** beskriver en klass grafiskt med dess instansvariabler och metoder.

Ett klassdiagram har tre fält: klassens namn, instansvariablerna och metoderna.

```mermaid
classDiagram
    class Klassnamn {
        Instansvariabler
        Metoder()
    }
```

Så här ser klassen `Account` från [exemplet med klassvariabel](#exempel-klassvariabel) ut i ett klassdiagram. **+** betyder `public` och **−** betyder `private`. Klassvariabler (`static`) är understrukna.

```mermaid
classDiagram
    class Account {
        -double balance
        -int accountNr
        -String ssn
        -String name
        -int accountCount$
        +Account(String ssn, String name)
        +withdrawal(double amount) void
        +deposit(double amount) void
        +getBalance() double
        +getSsn() String
        +getName() String
        +getAccountNr() int
    }
```

## Programmeringsparadigm

Ett **programmeringsparadigm** är ett grundläggande sätt att bygga upp ett program. 🌐 [Programmeringsparadigm i IT-ord](https://it-ord.computersweden.se/ord/programmeringsparadigm/). Två vanliga paradigm är *imperativ* och *funktionell* programmering. Skillnaden är vad koden beskriver:

- **Imperativ programmering** beskriver *hur* datorn ska göra, steg för steg.
- **Funktionell programmering** beskriver *vad* resultatet ska vara, med hjälp av funktioner.

I exemplen nedan löser båda samma problem: att summera de positiva talen i en array.

### Imperativ programmering

Ett imperativt program är en följd av satser som körs i en bestämd ordning. Satserna ändrar programmets **tillstånd**, det vill säga de värden som variablerna har just då. Du har arbetat imperativt sedan du skrev ditt första program, med tilldelningar, `if`-satser och slingor.

#### Exempel: summera imperativt

```java
public class ImperativeSum {

    public static void main(String[] args) {
        int[] numbers = {4, -2, 7, -5, 1};
        int sum = 0;

        for (int i = 0; i < numbers.length; i++) {
            if (numbers[i] > 0) {
                sum += numbers[i];
            }
        }

        System.out.println(sum);
    }
}
```

Programmet skriver ut `12`. Koden talar om hur summan räknas fram: börja på 0, gå igenom talen ett i taget och lägg till dem som är positiva. Variabeln `sum` ändras från 0 till 4, 11 och 12.

### Funktionell programmering

Ett funktionellt program byggs av funktioner som liknar matematiska funktioner. En funktion tar emot värden och returnerar ett nytt värde. Samma invärden ger alltid samma resultat, och funktionen ändrar inget utanför sig själv. Funktionerna kopplas ihop, så att resultatet från en funktion går vidare till nästa.

#### Exempel: summera funktionellt

```java
import java.util.Arrays;

public class FunctionalSum {

    public static void main(String[] args) {
        int[] numbers = {4, -2, 7, -5, 1};

        int sum = Arrays.stream(numbers)
                .filter(number -> number > 0)
                .sum();

        System.out.println(sum);
    }
}
```

Även det här programmet skriver ut `12`. Koden talar om vad som ska beräknas: summan av de tal som är större än 0. Du skriver ingen slinga, och `sum` får sitt värde en enda gång.[^stream]

### Jämför imperativ och funktionell programmering

| | Imperativ | Funktionell |
| --- | --- | --- |
| Beskriver | *Hur* programmet ska göra. | *Vad* resultatet ska vara. |
| Byggs av | Satser, till exempel tilldelningar och slingor. | Funktioner som kopplas ihop. |
| Variabler | Får nya värden medan programmet körs. | Behåller helst sitt värde. Funktionerna returnerar nya värden i stället. |
| Fördelar | Varje steg syns i koden och är lätt att styra. | Funktionerna är lätta att testa och återanvända, eftersom de inte påverkar varandra. |
| Nackdelar | I stora program kan det vara svårt att se var en variabel ändras. | Kan vara ovant och svårare att följa i början. |
| Exempel på språk | C, Pascal | Haskell, Clojure |

Många språk, bland annat Java och Python, stöder flera paradigm. Därför kan du blanda dem i samma program. 🌐 [Jämförelse av funktionell och imperativ programmering hos GeeksforGeeks](https://www.geeksforgeeks.org/theory-of-computation/difference-between-functional-and-imperative-programming/) (på engelska).

### Objektorienterad programmering

Det här momentet handlar om ett tredje paradigm, **objektorienterad programmering**. Där byggs programmet av objekt som har egna data och metoder. I Java skrivs metoderna oftast imperativt. Metoden `add` nedan ändrar till exempel objektets tillstånd.

#### Exempel: summera objektorienterat

Spara programmet som `ObjectOrientedSum.java`.

```java
class PositiveSum {
    private int sum = 0;

    public void add(int number) {
        if (number > 0) {
            sum += number;
        }
    }

    public int getSum() {
        return sum;
    }
}

public class ObjectOrientedSum {

    public static void main(String[] args) {
        int[] numbers = {4, -2, 7, -5, 1};
        PositiveSum positiveSum = new PositiveSum();

        for (int i = 0; i < numbers.length; i++) {
            positiveSum.add(numbers[i]);
        }

        System.out.println(positiveSum.getSum());
    }
}
```

Programmet skriver ut `12`. Objektet `positiveSum` håller reda på summan, och resten av programmet kan bara ändra den genom metoden `add`. Det är en fördel i program med många delar som hör ihop, till exempel konton eller spelfigurer. En nackdel är att små program får mer kod än de behöver.

I nästa moment möter du *händelsestyrd* programmering, där användarens handlingar avgör vilken kod som körs.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [The Java Tutorials: Classes and Objects](https://docs.oracle.com/javase/tutorial/java/javaOO/index.html): Oracles genomgång av klasser och objekt.

[^jframe]: Swing-komponenter ska egentligen skapas i Swings händelsetråd med `SwingUtilities.invokeLater`. För så här små program fungerar det ändå. Mer om grafiska gränssnitt kommer i nästa moment. 📖 [The Java Tutorials: Initial Threads](https://docs.oracle.com/javase/tutorial/uiswing/concurrency/initial.html).

[^lejos]: Exemplet har inte provkörts på en fysisk EV3 i samband med revisionen. Tidigare användes `RegulatedMotor` och `Delay.msDelay` i leJOS. I exemplet anropar Java automatiskt `close()` på båda motorerna när `try`-blocket lämnas. Då stannar de även vid fel.

[^konstruktor]: Programmets kod kan också ligga i konstruktorn, men en konstruktor bör bara göra objektet klart att använda.

[^paint]: I momentet om grafiska användargränssnitt ritar du i stället i en `JPanel` genom att ersätta metoden `paintComponent`. 📖 [The Java Tutorials: Performing Custom Painting](https://docs.oracle.com/javase/tutorial/uiswing/painting/index.html).

[^stream]: `Arrays.stream` gör arrayen till en ström av värden. `filter` släpper igenom de värden som uppfyller villkoret i lambdauttrycket `number -> number > 0`, och `sum` adderar dem. Du behöver bara kunna känna igen stilen. 📖 [API-dokumentationen för IntStream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html).
