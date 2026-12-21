---
titel: Uppgifter i objektorienterad programmering del 1
kurs: programmering-2
moment: 03-objektorienterad-programmering-del-1
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, objektorientering, gränssnitt, polymorfism, paradigm, kodstandard]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i objektorienterad programmering del 1

_Programmering 2 · Moment 3 · Objektorienterad programmering del 1 · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Utgå från [genomgången](objektorienterad-programmering.md). Lägg till spelbiblioteket 💻 [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar) i projektet för uppgift 2–6. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad är en klass?
2. Vad är ett objekt?
3. Vad innebär det att skapa en instans av en klass?
4. Vad kallas en variabel som deklareras direkt i en klass?
5. Vad är skillnaden mellan `public` och `private`?
6. Vad är en konstruktor och när körs den?
7. Vad innebär det att deklarera ett fält eller en metod som `static`?
8. Varför använder man åtkomstmetoder som börjar med `get` och `set`?
9. Vad är ett gränssnitt i Java?
10. Förklara nyckelorden `this` och `implements`.
11. **C-nivå.** Förklara polymorfism med exempel från [uppgift 5](#uppgift-5-cirklar-och-rektanglar-i-samma-array). Använd gärna en kompletterande källa. Frågan är frivillig.
12. Varför använder man en kodstandard? Förklara också hur dokumentation och testbar kod hjälper den som ska ändra i programmet senare.
13. Beskriv det objektorienterade paradigmet och ett annat programmeringsparadigm. Ge ett kort exempel på hur ett program delas upp i vart och ett av dem.
14. **C-nivå.** Biografen i [genomgången](objektorienterad-programmering.md#samma-problem-med-olika-paradigm) ska börja sälja pensionärsbiljetter. Jämför vad som behöver ändras i den procedurella och den objektorienterade lösningen.
15. **A-nivå.** Välj paradigm för två program: ett som räknar ut statistik ur en lång lista med mätvärden och ett som simulerar trafiken i en korsning. Motivera valen och ta upp nackdelar med dem.

## Praktiska uppgifter

### Uppgift 1. Ohms lag

Utgå från klassen `Physics` i genomgången. Lägg till tre statiska metoder som beräknar spänning, ström respektive resistans enligt Ohms lag. Dokumentera parametrarna, enheterna och returvärdena med Javadoc.

Generera HTML-dokumentationen med **Project → Generate Javadoc** i Eclipse eller kör följande i mappen med källfilen.

```sh
javadoc -encoding UTF-8 -d api Physics.java
```

Skapa en testklass och jämför resultaten för de tre metoderna med värden du har räknat ut för hand.

Byt sedan kod med en klasskamrat och granska varandras lösningar med frågorna nedan. Skriv ner minst en sak som är bra och en som kan förbättras. Gör en förbättring i din egen kod och visa granskningen och ändringen för läraren.

- Följer namn, indrag och klamrar [kodstandarden](objektorienterad-programmering.md#följ-en-kodstandard)?
- Går det att förstå vad metoderna gör utan att fråga den som skrev dem?
- Stämmer Javadoc-kommentarerna med koden, och framgår enheterna?
- Returnerar metoderna sina resultat, så att de går att testa?

### Uppgift 2. Rektangelns konstruktor

Byt parameternamnen i konstruktorn i teorins grafiska `Rectangle`-klass till `width`, `height`, `xPos`, `yPos` och `color`. Behåll typerna och parameterordningen. Använd `this` för att skilja fälten från parametrarna och kontrollera att programmet fortfarande kompilerar.

### Uppgift 3. Rendera fem rektanglar

Skapa fem olika `Rectangle`-objekt och spara dem i en array. Kontrollera att `Rectangle` implementerar `Drawable` och har metoden `draw`. Kör först följande program med din klass för att kontrollera att en rektangel kan visas.

```java
import java.awt.Color;

import se.egy.graphics.GameScreen;

public class RectangleTest {
    public static void main(String[] args) {
        GameScreen screen = new GameScreen("Rektanglar", 800, 600, false);
        Rectangle rectangle = new Rectangle(100, 300, 50, 70, Color.GREEN);
        screen.render(rectangle);
    }
}
```

Anropa sedan `render` med hela arrayen för att visa alla fem rektanglarna samtidigt.

### Uppgift 4. Rendera fyra cirklar

Skapa en klass `Circle` som implementerar `Drawable`. Använd `Graphics2D.fillOval` i `draw` och ange cirkelns diameter som både bredd och höjd. Spara fyra cirklar i en array och rendera dem med `GameScreen`.

### Uppgift 5. Cirklar och rektanglar i samma array

**C-nivå.** Skapa en array av typen `Drawable[]` och fyll den med två cirklar och två rektanglar. Skicka arrayen till `GameScreen.render`. Fundera på hur biblioteket kan anropa `draw` för varje element och ändå rita rätt figur.

### Uppgift 6. Flytta en rektangel

**C-nivå.** Bygg vidare på uppgift 3. Lägg till åtkomstmetoder för rektangelns x- och y-position. Vänta två sekunder efter den första renderingen. Flytta sedan en rektangel och rendera hela arrayen igen.

Använd `Thread.sleep(2_000)` i programmets huvudtråd. Lägg till `throws InterruptedException` i deklarationen av `main` så att ett avbrott kan avsluta testprogrammet.[^avbrott]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Kommandot javadoc](https://docs.oracle.com/en/java/javase/25/docs/specs/man/javadoc.html) beskriver hur du genererar API-dokumentation från Java-källkod.
- 📖 [Graphics.fillOval](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Graphics.html#fillOval(int,int,int,int)) visar hur du anger ovalens begränsningsrektangel.
- 📖 [Thread.sleep](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html#sleep(long)) beskriver paustiden i millisekunder och när metoden kastar `InterruptedException`.

[^avbrott]: Ett tomt `catch`-block som fångar alla undantag döljer informationen om att pausen avbröts.
