---
titel: Diagramteknik och generiska klasser
kurs: programmering-2
moment: 07-diagramteknik-och-generiska-klasser
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, uml, klassdiagram, generiska klasser]
---

# Diagramteknik och generiska klasser

_Programmering 2 · Moment 7 · Diagramteknik och generiska klasser · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Läs ett klassdiagram

UML står för *Unified Modeling Language*. Ett klassdiagram visar klasser och deras relationer. En klassruta kan ha tre delar med klassnamn, fält och metoder. Minustecknet betyder privat och plustecknet betyder publik. Fältets typ står efter fältnamnet. En metod kan också visa parametrar och returtyp.[^uml]

```mermaid
classDiagram
    class Account {
        -balance : double
        -accountNr : int
        -ssn : String
        -name : String
        -accountCount : int
        +Account(String, String)
        +withdrawal(double)
        +deposit(double)
        +getBalance() double
        +getSsn() String
        +getName() String
        +getAccountNumber() int
    }
```

## Skilj på relationerna

| Relation | UML-symbol | Exempel |
| --- | --- | --- |
| Generalisering | Heldragen linje med ofylld triangel mot superklassen. | `ShipEntity` ärver från `Entity`. |
| Association | Heldragen linje, ibland med en pil för navigeringsriktningen. | En kurs har registrerade elever. Eleverna kan gå flera kurser. |
| Delad aggregation | Ofylld diamant vid helheten. | Flera spelfigurer kan använda samma bild och bilden kan finnas kvar när en figur tas bort. En vanlig association räcker också när modellen bara behöver visa att figuren använder bilden. |
| Komposition | Fylld diamant vid helheten. | En meny består av menyalternativ som i modellen hör till högst en meny och tas bort tillsammans med den medan de ingår i den. |
| Beroende | Streckad pil mot klassen som används. | `Entity.draw` tar emot `Graphics2D` som parameter och använder det under anropet. |

```mermaid
classDiagram
    Entity <|-- ShipEntity
    Course -- Student : registrering
    Entity o-- Image : delad bild
    Menu *-- MenuItem : menyalternativ
    Entity ..> Graphics2D : ritar med
```

Välj relation utifrån vad objekten betyder i modellen.[^relation] I [spelexemplet](../06-spelprogrammering-del-2/spelprogrammering.md) tar `Entity` emot en bild i konstruktorn och sparar den. Bilden kan då delas mellan figurer. `Graphics2D` används däremot bara medan `draw` körs, vilket här visas som ett beroende.

## Generiska klasser

En generisk klass anger en eller flera typparametrar. I `ArrayList<Entity>` talar typargumentet `Entity` om vad listan får innehålla. Kompilatorn kan därmed kontrollera typerna när du lägger in eller hämtar en figur.

I `Car<T>` anger `T` typen på ägaren. Registreringsnumret är alltid en `String`. Spara klasserna i var sin fil.

```java
public class Car<T> {
    private final T owner;
    private final String registration;

    public Car(T owner, String registration) {
        this.owner = owner;
        this.registration = registration;
    }

    public T getOwner() {
        return owner;
    }

    public String getRegistration() {
        return registration;
    }
}
```

```java
public class CarTest {
    public static void main(String[] args) {
        Car<String> car = new Car<>("Lisa Exempel", "REG 123");
        String owner = car.getOwner();
        System.out.println(car.getRegistration() + ": " + owner);
    }
}
```

Med `Car<String>` kan du tilldela resultatet från `getOwner` direkt till en `String`. Med `Car<Person>` får du en `Person`. I båda fallen använder du samma klassdeklaration och kompilatorn kontrollerar typen vid anropet.[^generiska]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Länkade listor](../01-repetition-av-java/lankade-listor.md) använder typparametrar i en egen datastruktur.

### Externa resurser

- 📖 [UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) är Object Management Groups specifikation för notation och relationer.
- 📖 [Mermaids klassdiagram](https://mermaid.js.org/syntax/classDiagram.html) visar syntaxen för diagrammen i Markdown.

[^uml]: Se UML-specifikationens avsnitt om klassificerare, associationer och beroenden. I UML kan klassrutor utelämna fält och metoder när diagrammet fokuserar på relationerna.
[^relation]: Originalet använde en metodparameter som exempel på association och hur ett objekt skapades för att skilja aggregation från komposition. I UML beskriver relationen modellens struktur och ägarskap. En enskild kodrad avgör inte vilken UML-relation som passar.
[^generiska]: I originalet visades hur koden kunde se ut om man för hand ersatte `T` med `String` eller `Person`. Java skapar inte en separat källkodsklass för varje typargument. Se 📖 [Java Language Specification, §4.5–4.6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5).
