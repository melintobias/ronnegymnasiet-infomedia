---
titel: Länkade listor
kurs: programmering-2
moment: 01-repetition-av-java
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, datastrukturer, länkad lista, generiska klasser, javadoc]
licens: CC-BY-NC-SA-4.0
---

# Länkade listor

_Programmering 2 · Moment 1 · Repetition av Java · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**Förkunskaper:** [Generiska klasser i Java](../07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser.md#generiska-klasser) och 📖 [Oracles introduktion till generiska typer](https://dev.java/learn/generics/intro/).

## Referenser och noder

När du skapar en instans av en klass lagras adressen till objektet i en _referensvariabel_.

```java
AlienEntity alien = new AlienEntity();
```

Variabeln `alien` innehåller adressen i minnet till det nya objektet.

En länkad lista består av noder. Varje nod har en referens till ett objekt och en referens, `next`, till nästa nod. Den sista nodens `next` pekar inte på något, utan är `null`.

```mermaid
flowchart LR
    subgraph nod [" "]
        direction LR
        objekt[Objekt] ~~~ next[next]
    end
```

Listan håller reda på den första noden med `head` och den sista med `tail`.

```mermaid
flowchart LR
    head([head]) --> n1
    subgraph n1 [" "]
        direction LR
        o1[Objekt] ~~~ x1[next]
    end
    subgraph n2 [" "]
        direction LR
        o2[Objekt] ~~~ x2[next]
    end
    subgraph n3 [" "]
        direction LR
        o3[Objekt] ~~~ x3[next]
    end
    subgraph n4 [" "]
        direction LR
        o4[Objekt] ~~~ x4[next]
    end
    x1 --> n2
    x2 --> n3
    x3 --> n4
    x4 --> null([null])
    tail([tail]) --> n4
```

Klassen `Node` ser ut så här:[^next]

```java
public class Node<T> {
    public Node<T> next;
    private T element;

    public Node(T element) {
        this.element = element;
        next = null;
    }

    public T getElement() {
        return element;
    }
}
```

## Uppgift

Skriv en klass `LinkedList` som kan hantera objekt på liknande sätt som `ArrayList`.[^namn] Dokumentera alla metoder med 📖 [Javadoc](https://docs.oracle.com/en/java/javase/25/docs/specs/javadoc/doc-comment-spec.html).

Utgå från klassen `Node` ovan och koden nedan. Ersätt kommentarerna `// Egen kod` med din egen kod.

```java
public class LinkedList<T> {
    private Node<T> head;
    private Node<T> tail;
    private int size;

    public LinkedList() {
        head = tail = null;
        size = 0;
    }

    /**
     * Lägger till ett element sist i listan.
     *
     * @param element elementet som ska läggas till
     */
    public void add(T element) {
        Node<T> node = new Node<>(element);
        // Egen kod
        size++;
    }

    /**
     * Hämtar elementet på en viss position.
     *
     * @param pos positionen, där 0 är det första elementet
     * @return elementet på positionen
     */
    public T get(int pos) {
        Node<T> temp = head;
        // Egen kod
        return temp.getElement();
    }
}
```

För betyget C ska listan ha följande metoder:

| Metod | Beskrivning |
| --- | --- |
| `add(T element)` | Lägger till ett element sist i listan. |
| `get(int pos)` | Hämtar elementet på position `pos`. |
| `getSize()` | Returnerar antalet element i listan.[^size] |
| `isEmpty()` | Returnerar `true` om listan är tom, annars `false`. |
| `clear()` | Tömmer listan. |

För betygen B och A ska listan även ha följande metoder. Metoderna markerade med (A) krävs för A.

| Metod | Beskrivning |
| --- | --- |
| `removeLast()` | Tar bort det sista elementet i listan. |
| `addFirst(T element)` | Lägger till ett element först i listan. |
| `removeFirst()` | Tar bort det första elementet i listan. |
| `remove(int pos)` | Tar bort elementet på position `pos`. (A) |
| `insert(T element, int pos)` | Infogar ett element på position `pos`. (A) |

Du redovisar uppgiften muntligt. Det kan också ingå ett praktiskt test där du ska ändra i klassen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️ [Länkade listor i praktiken](https://youtu.be/3eLnr1nusss) visar hur teorin om länkade listor blir kod.

[^next]: Fältet `next` är `public` för att koden ska bli kort. I ett riktigt bibliotek är det `private` och klassen `Node` en privat nästlad klass i listan, så att ingen utanför listan kan ändra länkarna. Se till exempel hur 📖 [`java.util.LinkedList`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedList.html) döljer sina noder.

[^namn]: Javas standardbibliotek har redan en klass med namnet `LinkedList` i paketet `java.util`. Din klass fungerar så länge du inte importerar `java.util.LinkedList` i samma fil.

[^size]: Javas samlingsklasser kallar motsvarande metod `size()`. Uppgiften behåller namnet `getSize()`, men du kan gärna använda `size()`.
