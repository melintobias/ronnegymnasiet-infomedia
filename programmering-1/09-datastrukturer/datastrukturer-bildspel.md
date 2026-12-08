---
titel: Datastrukturer i korthet
kurs: programmering-1
moment: 09-datastrukturer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, datastrukturer, arraylist, hashmap, stack, kö]
---

# Datastrukturer i korthet

_Programmering 1 · Moment 9 · Datastrukturer · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](datastrukturer.md).

## Samlingsklasser

Java har ett antal samlingsklasser, datastrukturer, för att organisera data. Arrayen är en effektiv och enkel datastruktur. De nya datastrukturerna kan ses som ett komplement till den:

- `ArrayList`
- `HashMap`
- `Stack`
- `Queue`

Se [Vad är en datastruktur?](datastrukturer.md#vad-är-en-datastruktur).

## ArrayList

En `ArrayList` växer automatiskt. Med `add(index, e)` kan du lägga in ett element mitt i listan, och elementen efter flyttas då ett steg. Se [ArrayList](datastrukturer.md#arraylist).

```java
ArrayList<String> arrayList = new ArrayList<>();
arrayList.add("Lisa");
arrayList.add("Jan");
arrayList.add("Eva");
arrayList.add(1, "Ulf"); // Lisa, Ulf, Jan, Eva

for (int i = 0; i < arrayList.size(); i++) {
    System.out.println(arrayList.get(i));
}
```

| Metod | Beskrivning |
| --- | --- |
| `add(e)` | Lägger till ett element sist i listan. |
| `add(index, e)` | Lägger till ett element på index `index`. |
| `clear()` | Tömmer listan. |
| `get(index)` | Returnerar elementet på index `index`. |
| `isEmpty()` | Returnerar `true` om listan är tom. |
| `remove(index)` | Tar bort elementet på index `index`. |
| `remove(object)` | Tar bort objektet ur listan. |
| `size()` | Returnerar antalet element i listan. |

## HashMap

En `HashMap` sparar element med nycklar. Se [HashMap](datastrukturer.md#hashmap).

```java
HashMap<String, String> personMap = new HashMap<>();
personMap.put("19880201-XXXX", "Henrik Bygren");

for (String key : personMap.keySet()) {
    System.out.println(key + ", " + personMap.get(key));
}
```

| Metod | Beskrivning |
| --- | --- |
| `clear()` | Tar bort alla element. |
| `containsKey(key)` | Returnerar `true` om nyckeln finns. |
| `get(key)` | Returnerar elementet med nyckeln `key`. |
| `isEmpty()` | Returnerar `true` om samlingen är tom. |
| `put(key, e)` | Lägger till ett element med nyckeln `key`. |
| `remove(key)` | Tar bort elementet med nyckeln `key`. |
| `size()` | Returnerar antalet element. |

## Stack och kö

En stack följer principen LIFO, sist in först ut. `push` lägger ett element överst. `pop` tar bort det översta. `peek` hämtar det översta elementet utan att ta bort det. Se [Stack](datastrukturer.md#stack).

Diagram efter Data stack.svg, Wikimedia Commons, allmän egendom.

```mermaid
block-beta
    columns 3
    ny["Element läggs till<br/>push"] space ut["Element tas bort<br/>pop"]
    space topp["Översta elementet"] space
    space e2["Element"] space
    space e3["Element"] space
    space e4["Element"] space
    space e5["Element"] space
    ny --> topp
    topp --> ut
```

En kö följer principen FIFO, först in först ut. `add` lägger ett element sist. `poll` tar bort det första. `peek` hämtar det första elementet utan att ta bort det. Se [Queue, kö](datastrukturer.md#queue-kö).

Diagram efter Data Queue.svg, Wikimedia Commons, CC BY-SA 3.0.

```mermaid
flowchart LR
    in[Element] -->|add| bak
    subgraph ko[Kö]
        bak[Element längst bak] ~~~ e2[Element] ~~~ e3[Element] ~~~ e4[Element] ~~~ fram[Element längst fram]
    end
    fram -->|poll| ut[Element]
```

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
