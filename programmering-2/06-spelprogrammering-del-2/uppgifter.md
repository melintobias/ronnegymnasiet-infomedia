---
titel: Uppgifter i spelprogrammering del 2
kurs: programmering-2
moment: 06-spelprogrammering-del-2
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, arv, bildfrekvens]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i spelprogrammering del 2

_Programmering 2 · Moment 6 · Spelprogrammering del 2 · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Utgå från spelexemplet i [genomgången](spelprogrammering.md). Redovisa teorifrågan muntligt tillsammans med uppgifterna. Förklara vad den abstrakta klassen `Entity` bidrar med och varför olika spelfigurer kan förflytta sig på olika sätt. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Praktiska uppgifter

### Uppgift 1. Kör spelexemplet

Starta spelet och kontrollera att skeppet visas och kan styras åt båda hållen.

### Uppgift 2. Placera skeppet vid start

Placera skeppet mitt i sidled och 10 pixlar ovanför nedre kanten. Använd `gameScreen.getWidth()`, `gameScreen.getHeight()` och bildens bredd och höjd. Prova två olika fönsterstorlekar.

### Uppgift 3. Håll skeppet på spelplanen

Lägg till `getWidth` och `getHeight` i `Entity` och returnera bildens bredd respektive höjd i pixlar. Begränsa skeppets x-position så att hela bilden stannar i fönstret även när ett uppdateringssteg är ovanligt stort.

### Uppgift 4. Lägg till en fallande figur

Skapa `AlienEntity` som ärver från `Entity`. Sätt riktningen till 0 i x-led och 1 i y-led. Låt figuren röra sig nedåt med 20 pixlar per sekund och stanna strax innan dess bild når nedre kanten. Lägg 💻 [alien.png](../02-spelprogrammering-del-1/kod/graphics/alien.png) i resursmappen och använd bilden för att visa ett objekt av klassen.

### Uppgift 5. Samla figurerna

Skapa fem fallande figurer på olika positioner. Lägg dem och skeppet i en `ArrayList<Entity>` med namnet `spriteList`. Lägg skeppet först och anropa `move` för varje figur i listan. Skicka hela listan till `GameScreen.render`.

### Uppgift 6. Prova olika bildfrekvenser

Använd begränsningen från genomgången och prova 30 respektive 60 FPS. Mät den faktiska bildfrekvensen genom att räkna renderade bilder under ett tidsintervall. Jämför hur långt en figur hinner röra sig på en sekund i båda fallen.

### Uppgift 7. Undersök positionens typ

**C-nivå.** Förklara varför positionerna lagras som `double`. Prova i en kopia av projektet att använda `int` och jämför vad som händer med små förflyttningar per uppdatering.

Visa spelet för läraren och förklara hur arv och dynamisk bindning används när figurerna uppdateras och ritas.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
