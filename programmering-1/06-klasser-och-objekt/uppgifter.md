---
titel: Uppgifter om klasser och objekt
kurs: programmering-1
moment: 06-klasser-och-objekt
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, klasser, objekt, konstruktor, inkapsling, klassdiagram, ev3dev]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om klasser och objekt

_Programmering 1 · Moment 6 · Klasser och objekt · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](klasser-och-objekt.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifterna 1, 6 och 7 kräver en LEGO Mindstorms EV3 med ev3dev. Se [ev3dev med LEGO Mindstorms EV3](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md).

## Teoriuppgifter

1. Vad är en **klass**?
2. Vad är ett **objekt**?
3. Vad menas med att skapa en **instans av en klass**?
4. Visa med **kod** hur du skapar en instans av klassen `JFrame`.
5. Vilket **namn** gav du referensen i uppgift 4?
6. Vad kallas en variabel som tillhör en klass?
7. Vad är skillnaden mellan **`public`** och **`private`**?
8. Vad är en **konstruktor**, och vad gör den?
9. Vilken regel gäller för konstruktorns namn?
10. Vad innebär det att något deklareras med **`static`**?
11. Varför använder man **set- och get-metoder** (åtkomstmetoder)?
12. Vilket **programmeringsparadigm** visar varje exempel: imperativ, objektorienterad eller funktionell programmering? Motivera. Läs om dem i [Programmeringsparadigm](klasser-och-objekt.md#programmeringsparadigm).
    1. `int count = (int) Arrays.stream(ages).filter(age -> age >= 18).count();`
    2. `Account account = new Account("20080101-XXXX", "Kim"); account.deposit(500);`
    3. `int i = 0; while (i < 10) { System.out.println(i); i++; }`
13. **C-nivå.** Ett program ska hålla reda på bokningarna i en idrottshall. Jämför två paradigm. Vilka för- och nackdelar har de för det här programmet, och vilket skulle du välja?

## Praktiska uppgifter

### Uppgift 1

Läs avsnittet [Sensorer](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md#sensorer) i guiden om ev3dev.

Roboten ska köra rakt fram mot en vägg med en markering. På vägen står ett ungefär 40 cm brett hinder. Roboten ska väja för hindret och sedan återvända till sin rutt.

Pilarna visar robotens väg och den prickade linjen visar den ursprungliga rutten. Roboten svänger vid punkterna 1–4.

```mermaid
block-beta
    columns 9
    robot["🤖 Robot"] space p1(("1")) space hinder["Hinder<br>cirka 40 cm"] space p4(("4")) space vagg["Vägg med<br>markering"]
    space:9
    space:2 p2(("2")) space:3 p3(("3")) space:2

    robot --> p1
    p1 -.- hinder
    hinder -.- p4
    p1 --> p2
    p2 --> p3
    p3 --> p4
    p4 --> vagg

    style hinder stroke-width:3px
    style vagg stroke-width:3px
```

### Uppgift 2

Utgå från programmet i [exemplet med ett eget fönster](klasser-och-objekt.md#exempel-ett-eget-fönster). Rita en fylld röd cirkel med radien 30 bildpunkter på positionen (50, 30).

### Uppgift 3

Utgå från klassen `Person` i [exemplet med klassen Person](klasser-och-objekt.md#exempel-klassen-person). Gör om klassen så att den följer klassdiagrammet nedan.

```mermaid
classDiagram
    class Person {
        +String name
        +String ssn
        +String phone
        +printInfo() void
    }
```

`printInfo()` ska skriva ut namn, personnummer (`ssn`) och telefonnummer.

Skriv också en testklass, `PersonTest`, som testar klassen `Person`.

### Uppgift 4

**C-nivå.** Utgå från klassen `Person` i exemplen [konstruktor med parametrar](klasser-och-objekt.md#exempel-konstruktor-med-parametrar) och [privata instansvariabler](klasser-och-objekt.md#exempel-privata-instansvariabler). Gör om klassen så att den följer klassdiagrammet nedan.

```mermaid
classDiagram
    class Person {
        -String name
        -String ssn
        -String phone
        +Person(String name, String ssn, String phone)
        +getName() String
        +getSsn() String
        +getPhone() String
        +setPhone(String phone) void
    }
```

Konstruktorn tar emot parametrarna `name`, `ssn` och `phone`.

Skriv också en testklass, `PersonTest`, som testar klassen `Person`. Alla metoder ska testas.

### Uppgift 5

**C-nivå.** Utgå från programmet i [exemplet med ett eget fönster](klasser-och-objekt.md#exempel-ett-eget-fönster). Skapa klassen `Square` enligt klassdiagrammet nedan. Metoden `draw` ritar en fylld kvadrat med sin färg, sin position och sin sida.

```mermaid
classDiagram
    class Square {
        -int xPos
        -int yPos
        -int side
        -Color color
        +Square(int xPos, int yPos, int side, Color color)
        +setColor(Color color) void
        +setPos(int xPos, int yPos) void
        +setSide(int side) void
        +draw(Graphics g) void
    }
```

Testa klassen med programmet nedan.[^square]

```java
import java.awt.Color;
import java.awt.Graphics;

import javax.swing.JFrame;

@SuppressWarnings("serial") // Fönstret sparas aldrig till fil
public class SquareTest extends JFrame {
    private final Square s1 = new Square(20, 30, 40, Color.RED);
    private final Square s2 = new Square(120, 130, 120, Color.BLUE);

    public void showWindow() {
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setSize(400, 300);
        setVisible(true);
    }

    public void test() {
        s1.setPos(200, 50);
        s2.setColor(Color.BLACK);
        s2.setSide(80);
        repaint();
    }

    @Override
    public void paint(Graphics g) {
        super.paint(g);
        s1.draw(g);
        s2.draw(g);
    }

    public static void main(String[] args) {
        SquareTest window = new SquareTest();
        window.showWindow();
        window.test();
    }
}
```

### Uppgift 6

**C-nivå.** Framför väggen finns en svart linje. När färgsensorn upptäcker linjen ska roboten stanna.

Mät först vad sensorn ger för olika underlag. Använd rödljusläget, som i avsnittet [Sensorer](../01-introduktion/ev3dev-med-lego-mindstorms-ev3.md#sensorer) i guiden om ev3dev.[^ambient]

**I korthet**

Fyll i det som saknas i pseudokoden.

```text
Ev3.Sensor color = new Ev3.Sensor(3, "color", "COL-REFLECT");

// I while-slingan
if (color.value() <= ...) {
    // Stanna
}
```

### Uppgift 7

**C-nivå.** Programmera roboten att följa en linje med en PID-regulator. Använd [Miniprojekt 3.1](miniprojekt-3-1.md).

Visa upp roboten och förklara hur PID-regleringen fungerar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^square]: Utan `super.paint(g)` raderas inte de gamla kvadraterna, och då kan flera kvadrater synas samtidigt.

[^ambient]: Rödljusläget mäter hur mycket rött ljus underlaget reflekterar och skiljer därför bättre än läget för omgivande ljus mellan svart tejp och ett ljust underlag.
