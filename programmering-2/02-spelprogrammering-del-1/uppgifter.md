---
titel: Uppgifter i spelprogrammering del 1
kurs: programmering-2
moment: 02-spelprogrammering-del-1
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, keylistener, gränssnitt]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i spelprogrammering del 1

_Programmering 2 · Moment 2 · Spelprogrammering del 1 · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Grunderna i spelprogrammering del 1](spelprogrammering.md) innan du börjar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Varför implementerar klassen `Game` gränssnittet `KeyListener`?
2. När anropas metoden `keyPressed`?
3. Förklara hur ett gränssnitt (interface) fungerar.

## Praktiska uppgifter

### Uppgift 1

Se till att spelet från genomgången fungerar och går att köra. Skriv in den kod som saknas.

### Uppgift 2

Se till att

- `player` även kan förflytta sig i y-led,
- `player` inte kan åka utanför skärmen (gör det i metoden `update`),
- spelet avslutas med `System.exit(0)` när du trycker på Esc,
- **C-nivå.** Låt beräkningarna av skärmens kanter använda bredden och höjden från `GameScreen` (`getWidth()` och `getHeight()`). Om spelfönstrets storlek ändras ska punkten ovan fungera utan att du ändrar koden. Spelet blir med andra ord skalbart.

### Uppgift 3

Byt den svarta bakgrunden mot en bild som passar i ett rymdspel. Gör det i metoden `loadImages`. `GameScreen` har en metod, `setBackground`, som ställer in en bakgrundsbild.

### Uppgift 4

Skapa ett nytt projekt med namnet `SpaceInvader`. Det nya spelet ska uppfylla följande krav:

- En spelfigur som heter `ship` i stället för `player` placeras längst ner på skärmen.
- Spelfiguren använder bilden 💻 [`ship.png`](kod/graphics/ship.png).
- Spelfiguren kan bara förflyttas med vänster- och högerpilen.
- Spelfiguren kan inte åka utanför skärmen.
- Spelet avslutas när du trycker på Esc.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
