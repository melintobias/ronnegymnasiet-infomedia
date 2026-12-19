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
    roll: original
taggar: [java, uml, användningsfall, klassdiagram, generiska klasser, generiska metoder]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i diagramteknik och generiska klasser

_Programmering 2 · Moment 7 · Diagramteknik och generiska klasser · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Utgå från [genomgången](diagramteknik-och-generiska-klasser.md). Redovisa teorifrågorna muntligt tillsammans med de praktiska uppgifterna. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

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

5. Vad är ett användningsfall? Förklara varför det är bra att beskriva undantagen innan du skriver kod.
6. Var skrivs typparametern i en generisk metod, och hur vet kompilatorn vilken typ den står för vid ett anrop?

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

### Uppgift 3. Från problem till egen design

Välj ett litet problem som går att lösa med ett program, till exempel bokning av ett grupprum, en poängräknare för en turnering eller ett register över en samling. Stäm av omfattningen med läraren innan du börjar.

1. Beskriv problemet och vem som ska använda programmet med några meningar. Skriv också vad som inte ingår.
2. Skriv minst två användningsfall med aktör, mål och steg enligt [genomgången](diagramteknik-och-generiska-klasser.md#beskriv-användningsfall).
3. Dela upp användningsfallen i delproblem.
4. Rita ett klassdiagram i ett modelleringsverktyg. Det ska ha minst tre klasser, med fält, metoder och relationer. Välj klasserna själv.
5. Skriv kod för minst ett av användningsfallen utifrån diagrammet. Det räcker med utskrifter i konsolen.
6. Jämför koden med diagrammet. Skriv ner vad du behövde ändra i designen och varför, och uppdatera diagrammet.

Lämna in användningsfallen, klassdiagrammet, koden och din jämförelse enligt lärarens instruktioner.

**C-nivå.** Beskriv även undantag i användningsfallen och hantera minst ett av dem i koden. Motivera vilka klasser och relationer du har valt.

**A-nivå.** Ta fram två olika designer för samma problem. Jämför hur de klarar en ändring, till exempel ett nytt användningsfall, och motivera vilken du valde.

### Uppgift 4. Skriv generiska metoder

Skriv en generisk metod `getFirst` som returnerar det första elementet i en lista. Bestäm vad som ska hända när listan är tom. Anropa metoden med två listor som innehåller olika typer, till exempel `String` och `Car<String>`. Förklara vilken typ `T` står för i varje anrop. Lämna in koden tillsammans med uppgift 3.

**C-nivå.** Skriv en generisk metod `getMin` som returnerar det minsta elementet i en lista. Begränsa typen så att bara element som går att jämföra är tillåtna. Visa ett anrop som inte går att kompilera och förklara varför.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Object.toString](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html#toString()) beskriver vad en objektrepresentation ska innehålla.
- 📖 [PrintStream.println](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintStream.html#println(java.lang.Object)) beskriver hur ett objekt omvandlas till text vid utskrift.

[^canvas]: `GameScreen` kapslar in fönstret i spelprojektet. Kursiva klassnamn betyder i UML att klassen är abstrakt. `Image` och `Entity` är abstrakta.
