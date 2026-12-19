---
titel: Uppgifter i MVC och separation av logik
kurs: programmering-2
moment: 09-mvc-och-separation-av-logik
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, mvc, inkapsling, dubbelbuffring]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i MVC och separation av logik

_Programmering 2 · Moment 9 · MVC och separation av logik · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](mvc-och-separation-av-logik.md) och redovisa teorifrågorna muntligt tillsammans med det praktiska arbetet. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Förklara hur inkapslingen av `Canvas` och `JFrame` påverkar vad andra klasser kan göra med vyn.
2. Förklara skillnaden mellan att åsidosätta och att överlagra en metod. Ge exempel från spelet.
3. Beskriv dubbelbuffring och varför det kan minska flimmer.

## Praktiska uppgifter

### Grunduppgifter

1. Dela upp spelfigurer, styrenhet och startkod enligt avsnittet [Dela upp det befintliga spelet](mvc-och-separation-av-logik.md#dela-upp-det-befintliga-spelet). Behåll `GameScreen` som vy och kontrollera att spelet fungerar efter ändringen.
2. Repetera klasser, objekt, konstruktorer och gränssnitt. Visa exempel på varje begrepp i din egen kod.

### Fördjupning

1. Kör exemplet med `GameView`. Kontrollera tangentstyrningen och att `BufferStrategy` visar färdiga bilder.
2. Extrahera fönsterinställningarna till en privat metod `createWindow` som används från konstruktorn. Låt konstruktorn tilldela de färdiga komponenterna till vyns fält.
3. Följ anropen till de överlagrade `render`-metoderna. Samla upprepade delar i en gemensam metod i din egen lösning. Hämta grafikobjektet en gång per ritförsök och frigör det efteråt.
4. Byt ut `GameScreen` i ett spel du redan har gjort mot `GameView` från genomgången. Gör först anpassningarna i styrenheten och startklassen. Stäm av med läraren om vyn behöver ytterligare funktioner.
5. Utöka vyn så att den kan rita en valfri bakgrundsbild innan den ritar spelfigurerna.
6. **C-nivå.** Implementera egna funktioner motsvarande `beginRender`, `openRender` och `show`. Testa genom att rita figurer och text i samma bild.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
