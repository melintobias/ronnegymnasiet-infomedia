---
titel: Uppgifter om datastrukturer
kurs: programmering-1
moment: 08-datastrukturer
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, datastrukturer, arraylist, stack, kö, hashmap, filer]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om datastrukturer

_Programmering 1 · Moment 8 · Datastrukturer · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](datastrukturer.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad är en **datastruktur**?
2. Beskriv kort följande datastrukturer:
   1. `ArrayList`
   2. `Stack`
   3. `Queue`
   4. `HashMap`
3. Vilken datastruktur bör du välja om det viktigaste är att snabbt hitta ett visst element?
4. Vilken datastruktur bör du välja om du ofta går igenom alla element i tur och ordning?
5. Vad måste en klass implementera för att en instans av klassen ska kunna sparas i en fil?

## Praktiska uppgifter

### Uppgift 1

Skriv en metod som returnerar medelvärdet av talen i en `ArrayList`. Metodhuvudet ska se ut så här:

```java
public double average(ArrayList<Double> arrayList)
```

Testa också metoden.

### Uppgift 2

Skriv ett program som läser in ett antal heltal och lägger dem både i en stack och i en kö.

Töm sedan stacken och kön och skriv ut talen. Vad är skillnaden mellan utskrifterna?

En kö för heltal skapas till exempel så här:

```java
Queue<Integer> queue = new ArrayDeque<>();
```

### Uppgift 3

**C-nivå.** Skriv ett program som läser in ISBN och titlar på böcker i en `HashMap`.

Programmet ska uppfylla följande krav:

- Gränssnittet ska se ut som på bilden.

  ![Ett fönster med textfälten ISBN och Titel, en stor textyta, knapparna Lägg till, Sök på ISBN och Sök på titel och en etikett för sökresultatet.](../.img/08-datastrukturer/uppgifter-bocker.png)

- När användaren klickar på ***Lägg till*** ska boken läggas in i samlingen med ISBN som nyckel. ISBN och titel ska också skrivas ut i den stora textytan.
- När användaren klickar på ***Sök på ISBN*** ska en dialogruta visas där användaren kan mata in ett ISBN. Titeln och ISBN för boken som hittas ska visas i etiketten under knapparna.

En dialogruta för att mata in ISBN kan skapas så här:

```java
String isbn = JOptionPane.showInputDialog(null, "Ange ISBN");
```

### Uppgift 4

**A-nivå.** Uppgiften bygger vidare på uppgift 3.

Lägg till knappen ***Sök på titel***. När användaren klickar på knappen ska en dialogruta visas där hen kan mata in en boktitel. Titeln och ISBN för boken som hittas ska visas i etiketten under knapparna.

**Tips:** Gå igenom samlingen med en for-each-slinga och jämför varje titel med titeln som användaren matade in.

### Uppgift 5

**A-nivå.** Fortsätt med uppgift 3 eller 4 och skapa klassen `Book` enligt klassdiagrammet nedan.

```mermaid
classDiagram
    class Book {
        -String isbn
        -String bookTitle
        -String author
        +Book(String isbn, String bookTitle, String author)
        +getIsbn() String
        +getAuthor() String
        +getBookTitle() String
    }
```

Gör följande ändringar i programmet:

- Deklarera samlingen så här (namnet får du välja själv):

  ```java
  private HashMap<String, Book> bookMap = new HashMap<>();
  ```

- Lägg till ett textfält för författare.
- När användaren lägger till en bok ska den sparas i en instans av klassen `Book`, som läggs in i `bookMap`.
- När programmet avslutas ska `bookMap` sparas i en fil.
- När programmet startar ska `bookMap` läsas in från filen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
