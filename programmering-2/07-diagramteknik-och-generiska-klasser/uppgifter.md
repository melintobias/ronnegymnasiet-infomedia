---
titel: Uppgifter i diagramteknik och generiska klasser
kurs: programmering-2
moment: 07-diagramteknik-och-generiska-klasser
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, uml, klassdiagram, generiska klasser]
---

# Uppgifter i diagramteknik och generiska klasser

_Programmering 2 · Moment 7 · Diagramteknik och generiska klasser · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Utgå från [genomgången](diagramteknik-och-generiska-klasser.md). Redovisa teorifrågorna muntligt tillsammans med den praktiska uppgiften. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad står UML för, och vad visar ett klassdiagram?
2. Beskriv generalisering, association, delad aggregation och komposition. Förklara symbolerna du använder.
3. Rita ett klassdiagram över klasserna i figuren.[^canvas] Utgå från spelprojektet i moment 6 och förklara varför du valt varje relation.
4. Vad är en generisk klass? Ge ett exempel och förklara vad klassens typparameter används till.

```mermaid
classDiagram
    class GameMain
    class GameScreen
    class Entity {
        <<abstract>>
    }
    class ShipEntity
    class AlienEntity
    class Image {
        <<abstract>>
    }
```

## Praktiska uppgifter

### Uppgift 1. Använd två typer av ägare

Utgå från [Car i genomgången](diagramteknik-och-generiska-klasser.md#generiska-klasser) och [Person i moment 3](../03-objektorienterad-programmering-del-1/fran-klass-till-objekt.md#konstruktor-och-åtkomstmetoder). Lägg till en publik `toString()` i `Person` som returnerar namnet och märk metoden med `@Override`.

Kör sedan det här programmet. Spara det i `CarTest.java`. Förklara varför `getOwner()` får olika returtyper i de två anropen och hur samma klass kan hantera båda fallen.

```java
public class CarTest {
    public static void main(String[] args) {
        Car<String> first = new Car<>("Lisa Exempel", "REG 123");
        Car<Person> second = new Car<>(new Person("Robin Exempel", 30), "PEG 669");

        System.out.println(first.getOwner());
        System.out.println(second.getOwner());
    }
}
```

### Uppgift 2. Följ anropet till toString

**C-nivå.** Förklara var `toString` deklareras i Javas klasshierarki och vad som händer när `println` får en `Person`. Använd dynamisk bindning och polymorfism i förklaringen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Object.toString](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html#toString()) beskriver vad en objektrepresentation ska innehålla.
- 📖 [PrintStream.println](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintStream.html#println(java.lang.Object)) beskriver hur ett objekt omvandlas till text vid utskrift.

[^canvas]: Originalets figur visade `JFrame` och `Canvas` i stället för `GameScreen`, som kapslar in fönstret i spelprojektet. `Canvas` var dessutom kursiv, vilket i UML betyder att klassen är abstrakt, men 📖 [`java.awt.Canvas`](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Canvas.html) är en konkret klass. `Image` och `Entity` är abstrakta.
