---
titel: Från klass till objekt
kurs: programmering-2
moment: 03-objektorienterad-programmering-del-1
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, klasser, objekt, polymorfism]
---

# Från klass till objekt

_Programmering 2 · Moment 3 · Objektorienterad programmering del 1 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## En klass, flera objekt

En klass beskriver vilka fält och metoder en typ har. Tänk på en ritning som kan användas för att bygga flera modeller. Varje objekt har egna värden för sina instansfält, även om objekten skapades från samma klass.

| Referens | Klass | Namn | Ålder |
| --- | --- | --- | --- |
| `person1` | `Person` | Anna Exempel | 24 |
| `person2` | `Person` | Robin Exempel | 30 |

## Konstruktor och åtkomstmetoder

`new Person(...)` skapar ett objekt och anropar konstruktorn. I konstruktorn syftar `this.age` på objektets fält, medan `age` är värdet som skickades in. Fälten är privata. Andra klasser kan läsa och ändra åldern med `getAge` och `setAge`.

```java
public class Person {
    private final String name;
    private int age;

    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public void printInfo() {
        System.out.println(name + ", " + age + " år");
    }
}
```

Spara klassen i `Person.java` och följande testprogram i `PersonTest.java`. Ändringen av `person1` påverkar bara det objektet.

```java
public class PersonTest {
    public static void main(String[] args) {
        Person person1 = new Person("Anna Exempel", 24);
        Person person2 = new Person("Robin Exempel", 30);
        person1.setAge(person1.getAge() + 1);
        person1.printInfo();
        person2.printInfo();
    }
}
```

## Klassmetoder och instansmetoder

`Math.sqrt(9)` är ett anrop till en statisk metod. Anropet använder klassens namn. Den statiska metoden `main` kan också köras direkt. En instansmetod som `person1.printInfo()` använder värden från objektet den anropas på. Jämför [de två varianterna av SquareCalc](objektorienterad-programmering.md#varför-kan-ett-program-starta-från-en-klass).

## Ett fönster som objekt

Här skapar `new JFrame` ett fönster. Metoderna på objektet bestämmer fönstrets storlek, vad som händer när du stänger det och om det visas.[^swing]

```java
import javax.swing.JFrame;
import javax.swing.SwingUtilities;

public class WindowExample {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame window = new JFrame("Mitt fönster");
            window.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            window.setSize(400, 300);
            window.setVisible(true);
        });
    }
}
```

## Gränssnitt och polymorfism

Ett gränssnitt anger vilka metoder anropande kod kan använda. `AddXY` kan exempelvis användas där ett `CalculatorXY` förväntas. På samma sätt kan `GameScreen` ta emot både en bildbehållare och en rektangel som `Drawable`. När biblioteket anropar `draw` väljer Java implementationen för objektet som faktiskt skickades in.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Exemplet CalculatorXY och AddXY](objektorienterad-programmering.md#skapa-egna-gränssnitt) visar hur en klass uppfyller ett gränssnitts kontrakt.
- [Rita en rektangel med Drawable](objektorienterad-programmering.md#praktiskt-exempel-med-gränssnitt) visar hur gränssnittet används i spelbiblioteket.

### Externa resurser

- 📖 [Java Language Specification, kapitel 8](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html) beskriver klasser, fält, metoder och konstruktorer.

[^swing]: Originalet skapade fönstret direkt i `main`. Med 📖 [SwingUtilities.invokeLater](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/javax/swing/SwingUtilities.html#invokeLater(java.lang.Runnable)) körs fönsterkoden på Swings händelsetråd.
