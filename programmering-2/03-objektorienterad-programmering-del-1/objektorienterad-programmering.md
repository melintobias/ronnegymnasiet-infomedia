---
titel: Objektorienterad programmering del 1
kurs: programmering-2
moment: 03-objektorienterad-programmering-del-1
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, objektorientering, klasser, gränssnitt, polymorfism, paradigm, kodstandard, javadoc]
licens: CC-BY-NC-SA-4.0
---

# Objektorienterad programmering del 1

_Programmering 2 · Moment 3 · Objektorienterad programmering del 1 · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Börja med att repetera [grundläggande objektorienterad programmering från Programmering 1](../../programmering-1/06-klasser-och-objekt/klasser-och-objekt.md).

## Repetition av grundläggande OOP

Avsnittet är en snabb repetition av objektorienterad programmering (OOP) från Programmering 1, med ett antal kodexempel.

### Klasser och metoden main

Alla Javaprogram består av minst en klass.

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello World");
    }
}
```

Klassen heter `Hello`, och filen heter därför `Hello.java`. Klassen som programmet startar från ska ha en `main`-metod:

```java
public static void main(String[] args)
```

Den virtuella maskinen (JVM) anropar `main` när programmet startar. Därför har du hittills skrivit all programkod i `main`. Metoden tillhör klassen `Hello`, och en klass kan ha fler metoder och variabler.

En klass är en ritning. För att använda klassens vanliga metoder och variabler måste du först skapa ett objekt, en instans av klassen. Undantaget är metoder som är deklarerade med `static`. De kan anropas utan att du skapar något objekt, och det är därför dina program har fungerat hittills.

> [!NOTE]
> Metoder som är deklarerade med `static` kan anropas direkt via klassen, utan ett objekt.

De kallas _statiska metoder_ eller _klassmetoder_. Ett exempel som du redan har använt är `parseDouble` i klassen `Double`:

```java
String talStrang = "12.34";
double talDouble = Double.parseDouble(talStrang);
```

`Double` är en klass, och `parseDouble` är en statisk metod i den.

### Skapa egna klasser

> [!NOTE]
> Före varje deklaration utanför `main` står ett av nyckelorden `private` eller `public`. De styr synligheten. Det som är `public` kan användas utifrån, via objektet. Det som är `private` kan bara användas inuti objektet. Objektet blir då en svart låda.

#### En enkel klass

Den första klassen har en metod och två variabler. Variablerna kallas **instansvariabler**, **attribut** eller **fält**.

Klassen beskriver en person med två egenskaper, namn och ålder.

**Person.java**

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

Lägg märke till nyckelordet `this`. Det skiljer instansvariablerna från konstruktorns parametrar, som har samma namn.

> [!NOTE]
> Nyckelordet `this` refererar till den aktuella instansen av klassen.

Klassen `PersonTest` testar klassen `Person`. Den skapar två personer med namn och ålder och anropar sedan `printInfo()` för båda objekten.

**PersonTest.java**

```java
public class PersonTest {
    public static void main(String[] args) {
        // Skapar två instanser av klassen Person.
        // person1 och person2 är referenser till objekten.
        Person person1 = new Person("Anna Svensson", 52);
        Person person2 = new Person("Erik Johansson", 32);

        person1.printInfo();
        person2.printInfo();
    }
}
```

Raderna

```java
Person person1 = new Person("Anna Svensson", 52);
Person person2 = new Person("Erik Johansson", 32);
```

skapar två objekt i minnet. `person1` och `person2` är **referenser** till objekten. Instansvariablerna har samma namn i båda objekten, men de är olika variabler med olika innehåll.

```mermaid
flowchart LR
    klass["<b>Klass (ritning): Person</b><br>Instansvariabler: name, age<br>Metoder: printInfo()"]
    obj1["<b>Objekt i minnet</b><br>name = Anna Svensson<br>age = 52<br>printInfo()"]
    obj2["<b>Objekt i minnet</b><br>name = Erik Johansson<br>age = 32<br>printInfo()"]
    klass -- person1 --> obj1
    klass -- person2 --> obj2
```

Alla klasser har en konstruktor. Om du inte skriver någon skapar Java en tom konstruktor utan parametrar.

> [!NOTE]
> Konstruktorn är en metod som anropas när en instans av klassen skapas.

Konstruktorn har samma namn som klassen och ingen returtyp, inte ens `void`.

```java
public Person(String name, int age) {
    this.name = name;
    this.age = age;
}
```

### Åtkomstmetoder (set- och get-metoder)

Du kan se ett objekt som en svart låda. Om kod utanför objektet kan ändra instansvariablerna direkt kan den sätta ogiltiga värden, och det blir svårt att ändra klassen senare. Därför skyddar man oftast alla instansvariabler med nyckelordet `private`.

> [!NOTE]
> Om du vill ge åtkomst till privata instansvariabler skriver du metoder för det. De kallas **åtkomstmetoder**.

#### Exempel

Här skyddas instansvariablerna i `Person` med `private`. Klassen får åtkomstmetoder, men bara för `age`.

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

Nu går det inte längre att skriva

```java
person1.age = 52;
System.out.println(person1.age);
```

eftersom `age` är skyddad med `private`. I stället skriver du så här:

```java
person1.setAge(33);
System.out.println(person1.getAge());
```

Gör egna tester med klassen `PersonTest`.

### Varför kan ett program starta från en klass?

Ett körbart Javaprogram har en klass med metoden `public static void main(String[] args)`. Eftersom metoden är `static` behövs ingen instans av klassen för att anropa den. När JVM startar programmet letar den efter `main` och kör den.

Dina tidigare program har fungerat tack vare `main` och att alla egna metoder har varit deklarerade med `static`.

Om du vill använda instansmetoder kan du skapa en instans av klassen i `main` och sedan anropa metoderna via den instansen.

#### Exempel

Här är två varianter av en klass som kvadrerar heltal.

**Den gamla varianten**

```java
public class SquareCalc {
    public static int square(int a) {
        return a * a;
    }

    public static void main(String[] args) {
        int x = 5;
        System.out.println("Kvadraten på " + x + " = " + square(x));
    }
}
```

**Den nya varianten**

```java
public class SquareCalc {
    public int square(int a) {
        return a * a;
    }

    public static void main(String[] args) {
        SquareCalc calculator = new SquareCalc();
        int x = 5;
        System.out.println("Kvadraten på " + x + " = " + calculator.square(x));
    }
}
```

`main` skapar en instans av klassen och sparar referensen i `calculator`. Eftersom `square` är en instansmetod anropas den via `calculator`.

### Synlighet

Metoder och instansvariabler (fält) deklareras oftast med något av nyckelorden `public`, `private` eller `protected`. De anger vem som får använda metoden eller variabeln.

| Nyckelord | Betydelse |
| --- | --- |
| `public` | Alla får använda medlemmen. |
| `private` | Medlemmen kan bara användas inuti klassen. |
| `protected` | Ett mellanting mellan `public` och `private`. Används vid arv och tas upp senare.[^protected] |

## Mer om OOP och grafik

Programmen i avsnittet utvecklas vidare senare i kursen. Gör därför alla exempel.

### En enkel rektangelklass

Börja med klassen `Rectangle`, i en egen fil.

Se till att du har lagt till spelbiblioteket 💻 [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar) i projektet. Högerklicka på projektet, välj **Build Path → Add External Archives…** och välj jar-filen.

> [!WARNING]
> Java har redan en klass som heter `Rectangle`, i paketet `java.awt`. Om du importerar hela paketet med `import java.awt.*;` kan den krocka med din klass och ge märkliga fel. Importera därför bara de klasser du behöver, till exempel `import java.awt.Color;`.

```java
import java.awt.Color;

public class Rectangle {
    private int width;
    private int height;
    private int xPos, yPos;
    private Color color;

    /** Konstruktor */
    public Rectangle(int w, int h, int x, int y, Color c) {
        width = w;
        height = h;
        xPos = x;
        yPos = y;
        color = c;
    }

    public int getArea() {
        return width * height;
    }

    public int getOmk() {
        return 2 * width + 2 * height;
    }
}
```

Den andra filen, `RectangleTest.java`, testar klassen.

```java
import java.awt.Color;

public class RectangleTest {
    public static void main(String[] args) {
        Rectangle rect = new Rectangle(100, 300, 50, 70, Color.GREEN);
        int area = rect.getArea();
        System.out.println("Arean är " + area);
        System.out.println("Omkretsen är " + rect.getOmk());
    }
}
```

### Gränssnitt (interface)

Ett gränssnitt i Java påminner om en klass. Gränssnittet anger ett antal metoder, som sedan måste finnas i alla klasser som implementerar gränssnittet.

Du har redan använt gränssnittet `KeyListener`. Om du inte skriver dess metoder `keyPressed`, `keyReleased` och `keyTyped` får du kompileringsfel. `KeyListener` är speciellt, eftersom Java anropar metoderna automatiskt när någon trycker på en tangent.

#### Skapa egna gränssnitt

Exemplet nedan visar ett gränssnitt och en klass som implementerar det, så att du ser hur det fungerar. Du behöver inte testa koden. Senare implementerar rektangelklassen ett gränssnitt.

**Gränssnittet**

I Eclipse skapar du ett gränssnitt med **File → New → Interface**.

```java
public interface CalculatorXY {
    double calc();

    double getX();

    double getY();
}
```

Metoder i ett gränssnitt är alltid `public`, så du behöver inte skriva det.[^interface]

**En klass som implementerar gränssnittet**

```java
public class AddXY implements CalculatorXY {
    private double x, y;

    public AddXY(double x, double y) {
        this.x = x;
        this.y = y;
    }

    // De tre metoderna nedan MÅSTE implementeras
    @Override
    public double calc() {
        return x + y;
    }

    @Override
    public double getX() {
        return x;
    }

    @Override
    public double getY() {
        return y;
    }
}
```

Klassen måste innehålla de metoder som gränssnittet anger. Den kan också ha andra metoder. Annoteringen `@Override` gör att kompilatorn kontrollerar att metoden verkligen finns i gränssnittet.

#### Fördelen med gränssnitt

Du kommer inte att skapa så många egna gränssnitt i kursen, utan snarare använda färdiga.

##### Polymorfism

En fördel med gränssnitt är att de kan användas som parametertyp i metoder. Då kan metoden ta emot objekt av alla klasser som implementerar gränssnittet. Det kallas **polymorfism**: olika klasser kan skickas till samma metod, eftersom de implementerar samma gränssnitt.

Spelbiblioteket innehåller gränssnittet `Drawable`:

```java
import java.awt.Graphics2D;

public interface Drawable {
    /**
     * Renderar figuren eller bilden.
     *
     * @param g grafikobjektet som figuren ska renderas med
     */
    void draw(Graphics2D g);
}
```

Alla klasser som implementerar `Drawable` **måste** alltså ha metoden `draw`.

Så här är en av metoderna `render` i klassen `GameScreen` skriven (utdrag ur biblioteket):

```java
/**
 * Renderar en enskild Drawable.
 * Kan till exempel vara en bild som lagrats i en {@link ImgContainer}.
 *
 * @param drawable bildbehållaren
 */
public void render(Drawable drawable) {
    beginRender();
    drawable.draw(g);
    show();
}
```

Metoden tar emot ett objekt av typen `Drawable`. Objektet har därför garanterat en metod `draw`. Förenklat är det enda kravet att objektet har en `draw`-metod, och `render` använder objektet genom att anropa den.

En klass som implementerar `Drawable` kan alltså automatiskt renderas av `GameScreen` med `render`. Koden i `draw` måste förstås också vara skriven så att det fungerar i praktiken.

### Praktiskt exempel med gränssnitt

Nu fortsätter exemplet med rektangelklassen. Spelbiblioteket måste vara tillagt i projektet.

#### Klassen Rectangle

Klassen implementerar nu gränssnittet `Drawable`. Då måste den ha metoden `draw`, och rektangeln kan renderas av `GameScreen`.

Enligt gränssnittet tar `draw` emot ett objekt av klassen `Graphics2D`, som man kan rita grafik med. Här ritar det på `GameScreen`.

Det nya är `implements Drawable`, importen av biblioteket och metoden `draw`.

```java
import java.awt.Color;
import java.awt.Graphics2D;

import se.egy.graphics.Drawable;

public class Rectangle implements Drawable {
    private int width;
    private int height;
    private int xPos, yPos;
    private Color color;

    /** Konstruktor */
    public Rectangle(int w, int h, int x, int y, Color c) {
        width = w;
        height = h;
        xPos = x;
        yPos = y;
        color = c;
    }

    public int getArea() {
        return width * height;
    }

    public int getOmk() {
        return 2 * width + 2 * height;
    }

    @Override
    public void draw(Graphics2D g) {
        g.setColor(color);
        g.fillRect(xPos, yPos, width, height);
    }
}
```

#### Klassen RectangleTest

Nu skapar du en instans av `GameScreen` och renderar rektangeln på den. Det behövs bara **två** rader, men de måste stå på rätt ställe.

Skapa en instans av `GameScreen`:

```java
GameScreen gs = new GameScreen("Rektanglar", 800, 600, false);
```

Rendera rektangeln:

```java
gs.render(rect);
```

#### Lagra instanser i en array

En array med objekt skapas i flera steg. Först skapar du en tom array, här med plats för fyra `Rectangle`-objekt:

```java
Rectangle[] recArray = new Rectangle[4];
```

Sedan skapar du objekten och lägger in dem i arrayen. Exemplet visar två. Skapa de två andra själv.

```java
recArray[0] = new Rectangle(200, 100, 100, 200, Color.GREEN);
recArray[1] = new Rectangle(200, 100, 500, 400, Color.RED);
```

`GameScreen` ritar om hela skärmen varje gång `render` anropas. `render` kan också ta emot en array med objekt som ska renderas. Det är egentligen en annan metod med samma namn, en så kallad överlagring. Mer om det senare i kursen.

```java
gs.render(recArray);
```

## Klasser som inte kan instansieras

Ibland vill man samla ett antal användbara metoder inom ett område i en klass, som Javas egen klass `Math`. Då vill man förhindra att det går att skapa objekt av klassen och att andra klasser ärver från den.

Det gör du genom att skriva en tom konstruktor som är `private`. Då går det inte att skapa instanser av klassen. Nyckelordet `final` i klassdeklarationen förhindrar arv. `final` betyder oföränderlig.

Alla metoder som ska gå att använda måste då vara `static`.

### Exempel med en fysikklass

Exemplet visar också hur du skriver kommentarer enligt 📖 [Javadoc-standarden](https://docs.oracle.com/en/java/javase/25/docs/specs/javadoc/doc-comment-spec.html).

```java
/**
 * Klassen består av ett antal hjälpmetoder som förenklar
 * fysikaliska beräkningar.
 *
 * @author Henrik Bygren
 * @version 1.0
 * @since 2017-02-14
 */
public final class Physics {
    private Physics() {
    }

    /**
     * Beräknar sträckan vid konstant hastighet.
     *
     * @param velocity hastigheten
     * @param time     färdtiden
     * @return sträckan
     */
    public static double distance(double velocity, double time) {
        return velocity * time;
    }

    /**
     * Beräknar medelhastigheten.
     *
     * @param distance sträckan som har tillryggalagts
     * @param time     tiden för färden
     * @return medelhastigheten
     */
    public static double velocity(double distance, double time) {
        return distance / time;
    }

    /**
     * Beräknar tiden vid rörelse med konstant hastighet.
     *
     * @param distance sträckan
     * @param velocity medelhastigheten
     * @return tiden som färden har tagit
     */
    public static double time(double distance, double velocity) {
        return distance / velocity;
    }
}
```

## Programmeringsparadigm

Ett programmeringsparadigm är ett sätt att tänka när du delar upp ett program. Grunderna finns i [moment 6 i Programmering 1](../../programmering-1/06-klasser-och-objekt/klasser-och-objekt.md#programmeringsparadigm). Här jämförs tre sätt att strukturera samma program.

**Procedurell programmering är en typ av imperativ programmering.** I ett imperativt program beskriver du steg för steg *hur* datorn ska göra, och satserna ändrar variablernas värden. I ett procedurellt program delar du dessutom upp stegen i procedurer, som i Java är metoder. All procedurell kod är alltså imperativ, men imperativ kod är inte alltid procedurell. Även koden inuti ett objekts metoder är oftast imperativ.

| Paradigm | Programmet delas upp i | Typiskt i Java |
| --- | --- | --- |
| Procedurellt (en typ av imperativt) | Metoder som körs steg för steg och arbetar med data de får in. | `static`-metoder, loopar och variabler |
| Objektorienterat | Objekt som har både data och metoder och som samarbetar. | Klasser, gränssnitt och inkapsling |
| Funktionellt | Funktioner som räknar ut nya värden utan att ändra de gamla. | Strömmar och lambdauttryck |

Java är i grunden objektorienterat men ger stöd för alla tre sätten. I ett och samma program används de ofta tillsammans.

### Samma problem med olika paradigm

En biograf säljer biljetter för vuxna och barn och vill veta vad en bokning kostar. I den procedurella lösningen finns all kunskap om priser i en metod.

```java
import java.util.List;

public class ProceduralBooking {
    public static int getPrice(String type) {
        return switch (type) {
            case "vuxen" -> 120;
            case "barn" -> 60;
            default -> throw new IllegalArgumentException("Okänd biljettyp: " + type);
        };
    }

    public static int getTotal(List<String> types) {
        int total = 0;
        for (String type : types) {
            total += getPrice(type);
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(getTotal(List.of("vuxen", "vuxen", "barn"))); // 300
    }
}
```

I den objektorienterade lösningen vet varje biljett själv vad den kostar. Spara gränssnittet och klasserna i var sin fil.

```java
public interface Ticket {
    int getPrice();
}
```

```java
public class AdultTicket implements Ticket {
    @Override
    public int getPrice() {
        return 120;
    }
}
```

```java
public class ChildTicket implements Ticket {
    @Override
    public int getPrice() {
        return 60;
    }
}
```

```java
import java.util.List;

public class ObjectBooking {
    public static void main(String[] args) {
        List<Ticket> tickets = List.of(new AdultTicket(), new AdultTicket(), new ChildTicket());

        int total = 0;
        for (Ticket ticket : tickets) {
            total += ticket.getPrice();
        }
        System.out.println(total); // 300
    }
}
```

Uträkningen av summan kan också skrivas i funktionell stil. Byt ut loopen och variabeln `total` mot en ström.[^strom] Varje steg ger nya värden, och listan med biljetter ändras inte.

```java
int total = tickets.stream()
        .mapToInt(Ticket::getPrice)
        .sum();
```

`Ticket::getPrice` är en metodreferens. Den betyder att `getPrice` ska anropas på varje biljett.

### Välj paradigm efter problemet

Lösningarna ger samma svar. Skillnaden märks när programmet ska ändras.

- **En ny biljettyp, till exempel pensionär.** I den objektorienterade lösningen lägger du till en klass, och de befintliga klasserna behöver inte ändras. I den procedurella måste du ändra i `getPrice` och i alla andra metoder som skiljer på biljettyper.
- **En ny beräkning, till exempel åldersgräns.** I den procedurella lösningen lägger du till en metod. Om du lägger till en ny abstrakt metod i `Ticket` måste båda biljettklasserna implementera den.
- **Data som omvandlas i flera steg, till exempel filtrera, räkna om och summera.** Den funktionella stilen visar stegen i ordning och har inga variabler som ändras på vägen. När något ska förändras över tid, som en spelfigurs position, är det ofta enklare med objekt.

Kursens spel är objektorienterade. Ett spel har många figurer som var och en har ett eget tillstånd, och nya sorters figurer läggs till efter hand. En enstaka beräkning, som metoderna i `Physics` ovan, behöver däremot inget objekt.

## Läsbar och testbar kod

Kod läses av fler än den som skrev den. Därför finns gemensamma normer för hur kod ska se ut och dokumenteras. De gör det lättare att samarbeta, hitta fel och ändra i programmet senare.

### Följ en kodstandard

En kodstandard är en överenskommelse om hur koden skrivs. Vilken standard ni väljer är mindre viktigt än att alla följer samma. I kursen följer du 📖 [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html), med ett undantag: indraget är fyra blanksteg i stället för två.

| Regel | Exempel |
| --- | --- |
| Klasser och gränssnitt börjar med stor bokstav. | `ShipEntity`, `Drawable` |
| Metoder, fält, parametrar och lokala variabler börjar med liten bokstav. | `getArea`, `xPos` |
| Konstanter skrivs med versaler och understreck. | `MAX_SPEED` |
| `if`, `else`, `for`, `while` och `do` har alltid klamrar, även runt en enda sats. | `if (active) { move(); }` |
| Varje sats står på en egen rad, och en rad är högst 100 tecken. | |
| `@Override` skrivs alltid när en metod åsidosätter eller implementerar en annan.[^override] | |

Klamrarna i tabellen står på samma rad för att få plats. I koden börjar en ny rad efter `{`.

Eclipse kan formatera koden åt dig med **Source → Format**. Skapa först en egen profil under **Window → Preferences → Java → Code Style → Formatter**. Välj **Spaces only** som **Tab policy** och 4 som indrag. Formateringen rättar blanksteg och radbrytningar, men namnen måste du välja själv.

Metoden nedan går att köra, men den är svår att läsa.

```java
public static double Calc(double a,double b){
double X=a*b;
if(X>1000) X=X*0.9;
return X;}
```

Så här blir den med kodstandarden, tydliga namn och konstanter som förklarar talen:

```java
private static final double DISCOUNT_LIMIT = 1000;
private static final double DISCOUNT_FACTOR = 0.9;

public static double getTotalPrice(double unitPrice, double quantity) {
    double total = unitPrice * quantity;
    if (total > DISCOUNT_LIMIT) {
        total *= DISCOUNT_FACTOR;
    }
    return total;
}
```

### Skriv kod som går att testa

Kod är testbar när du kan köra en liten del för sig och jämföra resultatet med ett förväntat värde. Det är svårare med en metod som både räknar och skriver ut, eftersom testet då måste fånga upp och tolka utskriften:

```java
public static void printAverage(double a, double b) {
    System.out.println("Medelvärde: " + (a + b) / 2);
}
```

Låt i stället metoden returnera resultatet, och skriv ut det på ett annat ställe:

```java
public static double getAverage(double a, double b) {
    return (a + b) / 2;
}
```

Samma princip gäller inmatning. En metod som får sina värden som parametrar är lättare att testa än en som själv läser från tangentbordet. I [moment 5](../05-objektorienterad-programmering-del-2/testning-och-felsokning.md) skriver du automatiska tester för metoder som returnerar sina resultat.

### Dokumentera det som behövs

Javadoc beskriver för den som använder metoden vad den gör, vilka parametrar den tar och vad den returnerar, som i `Physics` ovan. En vanlig kommentar förklarar i stället för den som ändrar i koden varför den ser ut som den gör. Upprepa inte sådant som redan framgår av koden.

```java
i++; // Ökar i med 1 (onödig kommentar)

// Servern räknar spelare från 1, men listan börjar på 0.
int index = playerId - 1;
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^protected]: `protected` ger också åtkomst för klasser i samma paket. Utan nyckelord blir synligheten _paketsynlig_ (package-private). 📖 [Oracles handledning om åtkomstnivåer](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html).

[^strom]: Strömmar och lambdauttryck finns sedan Java 8. En ström beskriver en följd av steg som ska utföras på elementen. 📖 [Paketet java.util.stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html).

[^override]: Googles stilguide tillåter att `@Override` utelämnas när metoden i superklassen är märkt `@Deprecated`.

[^interface]: Att skriva `public` framför metoderna i ett gränssnitt är tillåtet men överflödigt, och 📖 [Java Language Specification, avsnitt 9.4](https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4) avråder från det.
