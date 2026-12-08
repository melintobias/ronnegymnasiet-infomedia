---
titel: Klasser och objekt i korthet
kurs: programmering-1
moment: 07-klasser-och-objekt
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, klasser, objekt, konstruktor, inkapsling, static]
---

# Klasser och objekt i korthet

_Programmering 1 · Moment 7 · Klasser och objekt · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](klasser-och-objekt.md).

## Klass och objekt

En **klass** är en beskrivning, som en ritning. Ett **objekt** är det verkliga som har skapats efter ritningen. Se [Skillnad mellan klass och objekt](klasser-och-objekt.md#skillnad-mellan-klass-och-objekt).

![Två likadana LEGO-robotar av modellen TRACK3R, byggda efter samma instruktion.](../.img/07-klasser-och-objekt/klasser-och-objekt-robotar.png)

## Från klass till objekt

`new JFrame()` skapar ett objekt av klassen `JFrame`, och referensen `window` pekar på det. Se [Från klass till objekt](klasser-och-objekt.md#från-klass-till-objekt).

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

![Ett tomt fönster, 400 gånger 300 bildpunkter.](../.img/07-klasser-och-objekt/klasser-och-objekt-fonster.png)

## En egen klass

Klassen `Person` har två instansvariabler och en metod. Varje objekt har sina egna värden. Se [En enkel klass](klasser-och-objekt.md#en-enkel-klass).

```java
Person person1 = new Person();
person1.name = "Henrik Bygren";
person1.age = 52;
person1.printInfo();
```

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

## Konstruktorn

Konstruktorn körs när en instans av klassen skapas. Den har samma namn som klassen och ingen returtyp. Se [Konstruktorn](klasser-och-objekt.md#konstruktorn).

```java
public Person(String name, int age) {
    this.name = name;
    this.age = age;
}
```

```java
Person person1 = new Person("Henrik Bygren", 52);
```

## Åtkomstmetoder

Instansvariabler skyddas med `private`. Set- och get-metoder ger kontrollerad åtkomst. Se [Åtkomstmetoder](klasser-och-objekt.md#åtkomstmetoder-set--och-get-metoder).

```java
public void setAge(int age) {
    this.age = age;
}

public int getAge() {
    return age;
}
```

## static

Medlemmar som deklareras med `static` nås via klassens namn utan att något objekt skapas. De delas av alla instanser. Därför kan JVM anropa `main` direkt när programmet startar. Se [Klassmetoder och klassvariabler](klasser-och-objekt.md#klassmetoder-och-klassvariabler).

```java
double root = Math.sqrt(9); // 3.0
```

Utan `static` måste metoden anropas på ett objekt:

```java
public class SquareCalc {

    public int square(int a) {
        return a * a;
    }

    public static void main(String[] args) {
        SquareCalc calc = new SquareCalc();
        int x = 5;
        System.out.println("Kvadraten av " + x + " = " + calc.square(x));
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
