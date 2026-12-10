---
titel: Objektorienterad programmering del 2
kurs: programmering-2
moment: 05-objektorienterad-programmering-del-2
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, arv, polymorfism, abstrakta klasser]
---

# Objektorienterad programmering del 2

_Programmering 2 · Moment 5 · Objektorienterad programmering del 2 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Kopiera projektet med rektanglar och cirklar från [moment 3](../03-objektorienterad-programmering-del-1/README.md). Använd samma version av 💻 [spelbiblioteket](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar) genom hela projektet.[^bibliotek]

## Arv och gränssnitt

Med `extends` låter du en klass bygga vidare på en superklass. En Java-klass kan ärva från en direkt superklass och implementera flera gränssnitt med `implements`. En klass som implementerar ett gränssnitt behöver uppfylla dess metodkontrakt. Ett gränssnitt med standardmetoder kan också bidra med kod.

En kvadrat är en rektangel med lika långa sidor. Vår `Square` kan återanvända beräkningarna och ritningen från `Rectangle`. Anropet `super(side, side, xPos, yPos, color)` skickar samma värde för bredd och höjd till rektangelns konstruktor. Kvadraten förblir en kvadrat eftersom klasserna här saknar metoder som ändrar den ena sidans längd för sig.

### Synlighet

`this` refererar till det aktuella objektet. Använd `super(...)` för att anropa superklassens konstruktor och `super.metod(...)` för att använda dess implementation av en metod.

| Modifierare | Åtkomst |
| --- | --- |
| `private` | Fältet kan användas i klassen där det deklareras. |
| `protected` | Fältet kan användas inom samma paket och även från subklasser i andra paket under vissa villkor.[^synlighet] |

Ett objekt av en subklass innehåller också tillståndet som superklassen initierar. Privata fält hanteras genom superklassens konstruktor och de metoder den exponerar.

### Åsidosätt en metod

Utgå från klassen [Person](../03-objektorienterad-programmering-del-1/fran-klass-till-objekt.md#konstruktor-och-åtkomstmetoder) i moment 3. En anställd har dessutom en lön. `Employee` åsidosätter `printInfo` och återanvänder utskriften från `Person`. Med `@Override` kontrollerar kompilatorn att metoden verkligen åsidosätter en metod från superklassen.

```java
public class Employee extends Person {
    private int salary;

    public Employee(int salary, String name, int age) {
        super(name, age);
        setSalary(salary);
    }

    public int getSalary() {
        return salary;
    }

    public final void setSalary(int salary) {
        if (salary < 0) {
            throw new IllegalArgumentException("Lönen får inte vara negativ.");
        }
        this.salary = salary;
    }

    @Override
    public void printInfo() {
        super.printInfo();
        System.out.println("Lön: " + salary);
    }
}
```

Även om en variabel har typen `Person` körs `Employee.printInfo` när variabeln refererar till en `Employee`. Valet av implementation vid körning kallas **dynamisk bindning**.

## Abstrakta klasser och polymorfism

En abstrakt klass kan samla gemensam kod och ange vilka metoder konkreta subklasser behöver tillhandahålla. Du kan skapa objekt av `Circle` och `Rectangle` och använda dem via typen `Shape`. Det är polymorfism. Exemplet använder `protected` för koordinater och färg så att subklasserna kan läsa dem direkt. I uppgifterna flyttar du åtkomsten till metoder.

Spara varje publik klass i en fil med samma namn som klassen. Importera gränssnittet `Drawable` från spelbiblioteket.

### Shape

```java
import java.awt.Color;
import java.awt.Graphics2D;

import se.egy.graphics.Drawable;

public abstract class Shape implements Drawable {
    protected int xPos;
    protected int yPos;
    protected Color color;

    protected Shape(int xPos, int yPos, Color color) {
        this.xPos = xPos;
        this.yPos = yPos;
        this.color = color;
    }

    @Override
    public abstract void draw(Graphics2D g);

    public abstract double getArea();

    public abstract double getOmk();
}
```

### Rectangle och Square

```java
import java.awt.Color;
import java.awt.Graphics2D;

public class Rectangle extends Shape {
    private final int width;
    private final int height;

    public Rectangle(int width, int height, int xPos, int yPos, Color color) {
        super(xPos, yPos, color);
        this.width = width;
        this.height = height;
    }

    @Override
    public void draw(Graphics2D g) {
        g.setColor(color);
        g.fillRect(xPos, yPos, width, height);
    }

    @Override
    public double getArea() {
        return (double) width * height;
    }

    @Override
    public double getOmk() {
        return 2.0 * width + 2.0 * height;
    }
}
```

```java
import java.awt.Color;

public class Square extends Rectangle {
    public Square(int side, int xPos, int yPos, Color color) {
        super(side, side, xPos, yPos, color);
    }
}
```

### Circle

För cirkeln väljer du samma diameter som bredd och höjd i `fillOval`. Dela diametern med `2.0` för att bevara halva pixelenheter i beräkningen.[^cirkel]

```java
import java.awt.Color;
import java.awt.Graphics2D;

public class Circle extends Shape {
    private final int diameter;

    public Circle(int diameter, int xPos, int yPos, Color color) {
        super(xPos, yPos, color);
        this.diameter = diameter;
    }

    @Override
    public void draw(Graphics2D g) {
        g.setColor(color);
        g.fillOval(xPos, yPos, diameter, diameter);
    }

    @Override
    public double getArea() {
        double radius = diameter / 2.0;
        return Math.PI * radius * radius;
    }

    @Override
    public double getOmk() {
        return Math.PI * diameter;
    }
}
```

### Testa figurerna tillsammans

En array av typen `Shape[]` kan innehålla olika konkreta figurer. I loopen bestämmer objektets typ vid körning om beräkningen ska använda cirkelns eller rektangelns formel. Samma princip gäller när `GameScreen` anropar `draw` för varje figur.

```java
import java.awt.Color;

import se.egy.graphics.GameScreen;

public class ShapeTest {
    public static void main(String[] args) {
        Shape[] shapes = {
            new Rectangle(30, 50, 10, 10, Color.WHITE),
            new Square(60, 80, 10, Color.GREEN),
            new Circle(101, 100, 100, Color.YELLOW),
            new Rectangle(60, 150, 300, 10, Color.RED),
            new Circle(50, 300, 300, Color.BLUE)
        };

        for (Shape shape : shapes) {
            System.out.printf("Area: %.2f, omkrets: %.2f%n",
                    shape.getArea(), shape.getOmk());
        }

        GameScreen screen = new GameScreen("Figurer", 800, 600, false);
        screen.render(shapes);
    }
}
```

## Arv eller komposition

Arv passar när subklassen representerar en specialisering av superklassen. När klassen behöver använda ett annat objekt kan den i stället lagra det i ett fält. Det kallas komposition. Ett spelbibliotek kan till exempel hålla sitt `JFrame` privat och erbjuda egna metoder för spelkoden. Då behöver spelkoden bara använda de metoder som biblioteket erbjuder.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Java Language Specification, kapitel 8](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html) beskriver arv, abstrakta klasser och åsidosättning av metoder.
- 📖 [Java Language Specification, §15.12.4.4](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4) beskriver hur Java väljer metodimplementation vid körning.

[^bibliotek]: Originalet hänvisade till version 6.9.4. Koden här är kontrollerad mot version 7.6.4, som används i moment 2.
[^synlighet]: För åtkomst från en subklass i ett annat paket gäller särskilda regler för vilken referens åtkomsten får ske genom. Se 📖 [Java Language Specification, §6.6.2](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.2).
[^cirkel]: Originalets heltalsdivision avrundade radien nedåt för udda diametrar, och metodernas returtyp `int` kapade decimalerna i resultatet. Här används `double` för både beräkningar och resultat.
