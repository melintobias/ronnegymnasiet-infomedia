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
    roll: original
taggar: [java, uml, användningsfall, klassdiagram, generiska klasser, generiska metoder]
licens: CC-BY-NC-SA-4.0
---

# Diagramteknik och generiska klasser

_Programmering 2 · Moment 7 · Diagramteknik och generiska klasser · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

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

## Från problem till klassdiagram

I uppgifterna hittills har klasserna ofta varit givna. När du utvecklar ett eget program börjar du i stället med ett problem. Analysera först vad programmet ska göra. Bestäm därefter vilka klasser som behövs, och skriv koden sist. Det är mycket lättare att ändra i ett diagram än i färdig kod.

Exemplet handlar om en skola som lånar ut datorer till elever.

### Beskriv användningsfall

Ett användningsfall beskriver vad en användare vill uppnå med programmet, steg för steg. Användaren kallas **aktör** och kan också vara ett annat system. Beskriv vad som händer, inte hur koden ska se ut.

| Del | Låna en dator |
| --- | --- |
| Aktör | Skolans it-tekniker |
| Mål | En elev får låna en ledig dator, och lånet registreras. |
| Förutsättning | Datorn finns i registret. |
| Steg | 1. Teknikern anger elev och dator.<br>2. Programmet kontrollerar att datorn är ledig.<br>3. Programmet sparar lånet med dagens datum.<br>4. Programmet bekräftar lånet. |
| Undantag | 2a. Datorn är redan utlånad. Programmet meddelar det, och inget lån sparas. |

Undantagen är viktiga. Det är där det visar sig vad programmet måste kontrollera.

Ett **användningsfallsdiagram** ger en översikt. I UML ritas aktören som en streckfigur och varje användningsfall som en ellips. I figuren nedan är aktören en ruta. Den större rutan visar vad som hör till programmet.

```mermaid
flowchart LR
    tekniker["Aktör: it-tekniker"]
    subgraph program [Datorutlåning]
        lana([Låna en dator])
        lamna([Lämna tillbaka en dator])
        lista([Visa försenade lån])
    end
    tekniker --- lana
    tekniker --- lamna
    tekniker --- lista
```

### Bryt ner problemet

Dela upp varje användningsfall i delproblem som är så små att du vet hur de ska lösas. ”Låna en dator” blir till exempel:

- hitta en dator med ett visst nummer
- ta reda på om datorn är ledig
- skapa ett lån med elev, dator och datum
- visa en bekräftelse eller ett felmeddelande.

Bestäm också vad som inte ingår. Här ingår inte reparationer och inloggning. Då blir det tydligt när programmet är klart.

### Hitta klasser och ansvar

Leta efter substantiv och verb i användningsfallen. Substantiven är förslag på klasser och fält, och verben är förslag på metoder. Alla ord blir inte klasser. ”Datum” räcker som ett fält, och ”teknikern” använder programmet men behöver inte finnas i det.

| Klass | Ansvar |
| --- | --- |
| `Computer` | Vet sitt nummer och sin modell. |
| `Borrower` | Vet elevens namn och klass. |
| `Loan` | Kopplar ihop en dator med en låntagare och vet när lånet började och om det är avslutat. |
| `LoanRegister` | Håller reda på registrerade datorer och deras lån. |

Ge varje klass ett tydligt ansvar. Om du behöver ordet ”och” många gånger för att beskriva en klass bör den kanske delas.

```mermaid
classDiagram
    class Computer {
        -number : int
        -model : String
        +getNumber() int
    }
    class Borrower {
        -name : String
        -schoolClass : String
        +getName() String
    }
    class Loan {
        -startDate : LocalDate
        -returned : boolean
        +isActive() boolean
        +close()
    }
    class LoanRegister {
        +findComputer(int number) Computer
        +isAvailable(Computer) boolean
        +lend(Computer, Borrower) Loan
        +returnComputer(Computer)
    }
    LoanRegister *-- "0..*" Loan
    LoanRegister --> "0..*" Computer
    Loan --> "1" Computer
    Loan --> "1" Borrower
```

### Pröva designen

Följ varje användningsfall genom diagrammet innan du skriver kod. Vilken metod anropas i varje steg, och har klassen den information som behövs?

1. Teknikern anger elev och datorns nummer. Programmet hämtar datorn med `findComputer(number)` och anropar `lend(computer, borrower)`.
2. `LoanRegister` anropar sin egen `isAvailable`, som söker efter ett aktivt lån med datorn.
3. Är datorn ledig skapas ett `Loan`, som sparas i registret och returneras.
4. Är datorn utlånad kastar `lend` ett undantag, och programmet visar ett meddelande.

Användningsfallet ”Visa försenade lån” avslöjar däremot en brist: `Loan` vet när lånet började men inte när datorn ska vara tillbaka. Fältet `dueDate` behöver läggas till. Det är precis sådant du vill upptäcka i diagrammet och inte i koden.

Rita diagrammen i ett modelleringsverktyg, till exempel något av dem under [`Läs mer`](README.md#externa-resurser) i momentets `README.md`. Uppdatera dem när du ändrar i designen, så att diagram och kod stämmer överens.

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

## Generiska metoder

Även en enskild metod kan vara generisk, oavsett om klassen är det. Typparametern skrivs inom vinkelparenteser före returtypen och gäller bara i metoden.

```java
import java.util.List;

public class ListTools {
    public static <T> T getLast(List<T> list) {
        if (list.isEmpty()) {
            throw new IllegalArgumentException("Listan är tom.");
        }
        return list.get(list.size() - 1);
    }

    public static void main(String[] args) {
        String name = getLast(List.of("Anna", "Robin", "Kim"));
        int number = getLast(List.of(3, 7, 5));
        System.out.println(name + " " + number); // Kim 5
    }
}
```

`<T> T getLast(List<T> list)` betyder att metoden tar emot en lista med element av någon typ `T` och returnerar ett element av samma typ. Kompilatorn avgör själv vad `T` är vid varje anrop. Därför behövs ingen typomvandling. Med `Object` i stället för `T` hade resultatet behövt omvandlas, och felaktiga omvandlingar hade märkts först när programmet kördes.

### Begränsa typen

Ibland behöver metoden göra något med elementen som inte alla typer klarar. För att hitta det största elementet måste elementen gå att jämföra. Med `extends` begränsar du vilka typer som är tillåtna. Lägg till metoden i `ListTools`.

```java
public static <T extends Comparable<T>> T getMax(List<T> list) {
    if (list.isEmpty()) {
        throw new IllegalArgumentException("Listan är tom.");
    }
    T max = list.get(0);
    for (T element : list) {
        if (element.compareTo(max) > 0) {
            max = element;
        }
    }
    return max;
}
```

`T extends Comparable<T>` betyder att `T` måste implementera gränssnittet `Comparable`, som har metoden `compareTo`. Nyckelordet är `extends` även när det gäller ett gränssnitt. `String` och `Integer` går att använda, men `getMax` med en lista av `Car<String>` går inte att kompilera.[^begransad]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [Länkade listor](../01-repetition-av-java/lankade-listor.md) använder typparametrar i en egen datastruktur.

### Externa resurser

- 📖 [UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) är Object Management Groups specifikation för notation och relationer.
- 📖 [Generic Methods](https://docs.oracle.com/javase/tutorial/java/generics/methods.html) är Oracles handledning om generiska metoder.
- 📖 [Mermaids klassdiagram](https://mermaid.js.org/syntax/classDiagram.html) visar syntaxen för diagrammen i Markdown.

[^uml]: Se UML-specifikationens avsnitt om klassificerare, associationer och beroenden. I UML kan klassrutor utelämna fält och metoder när diagrammet fokuserar på relationerna.
[^relation]: I UML beskriver relationen modellens struktur och ägarskap. En enskild kodrad avgör inte vilken UML-relation som passar.
[^generiska]: Java skapar inte en separat källkodsklass för varje typargument. Se 📖 [Java Language Specification, §4.5–4.6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5).
[^begransad]: Se 📖 [Bounded Type Parameters](https://docs.oracle.com/javase/tutorial/java/generics/bounded.html) i Oracles handledning. I Javas eget bibliotek är gränsen ofta skriven `Comparable<? super T>`, som även godtar typer där jämförelsen finns i en superklass.
