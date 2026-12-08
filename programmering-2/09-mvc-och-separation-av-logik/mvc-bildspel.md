---
titel: MVC i korthet
kurs: programmering-2
moment: 09-mvc-och-separation-av-logik
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, mvc, rendering]
---

# MVC i korthet

_Programmering 2 · Moment 9 · MVC och separation av logik · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Tre delar i samma program

- **Modellen** beskriver spelvärlden. Den kan innehålla spelfigurer, positioner och en karta över spelplanen.
- **Vyn** visar spelvärlden. Den kan vara spelbibliotekets `GameScreen` eller klassens egen `GameView`.
- **Styrenheten** tolkar inmatning, uppdaterar modellen och ber vyn rita den nya bilden.

En karta kan lagra rutornas innehåll som tal. Till exempel kan 0 betyda tom ruta och 1 betyda vägg. Vyn väljer färg eller bild för varje ruta. Det är kartans data som bestämmer var rutorna ligger.

## Följ en bild genom spelet

1. Styrenheten läser tangentstatusen och uppdaterar figurernas positioner.
2. Styrenheten anropar `view.render(figures)`.
3. Vyn förbereder ritytan och anropar `draw` för varje `Drawable`.
4. Vyn presenterar bufferten när figurerna är färdigritade.

Ett enskilt objekt kan renderas med `view.render(ship)`. En lista renderas med `view.render(figures)`. I båda fallen avgör objektens egna `draw`-metoder vad som ritas, så styrenheten behöver inte rita ut detaljerna.

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Dokument

- [Bygg en egen vy](mvc-och-separation-av-logik.md#bygg-en-egen-vy) visar var de tre delarna finns i kodexemplet.
- [Dubbelbuffring](mvc-och-separation-av-logik.md#dubbelbuffring) beskriver hur nästa bild ritas färdig innan den visas.
